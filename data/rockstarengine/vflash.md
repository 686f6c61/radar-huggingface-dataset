# rockstarengine/vflash

## Resumen

Vflash H3 Base16 Reverse LoRA es un adaptador experimental de bajo rango (LoRA) desarrollado por rockstarengine sobre el transformador DiT del modelo base MiniMaxAI/MiniMax-H3, en su variante FL2VA/Base. No se trata de un modelo base ni de un adaptador de destilación de pocos pasos, sino de un ajuste fino ligero que modifica únicamente las proyecciones de atención (QKV fusionada y proyección de salida) del generador de vídeo. Su propósito declarado es reducir artefactos de malla local, dobles contornos y mejorar la claridad estructural en una muestra limitada de animación y acción real.

El adaptador tiene 16.400.384 parámetros con rango 8 y alpha 8, y se distribuye como un único archivo safetensors de 65,6 MB con 208 tensores en FP32 que cubren 50 bloques DiT y 2 bloques TokenRefiner. Se aplica en el pipeline oficial de 16 pasos con un multiplicador de escala de −1,0, ya que la dirección positiva (+1,0) corresponde a la dirección de entrenamiento original y degradó la calidad en las pruebas piloto del autor.

Es relevante ahora por su carácter abierto y reproducible: fija una revisión concreta del modelo base, documenta el contrato exacto de carga con PEFT y DiffSynth y expone explícitamente su estado experimental (`training_only=true`, `quality_qualified=false`). No obstante, el propio autor advierte de que no es una solución universal a fotogramas defectuosos y de que identidad facial, interacción física, adherencia al prompt y audio no han superado una cualificación general de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer DiT (diffusion transformer) del modelo base MiniMax-H3, variante FL2VA/Base |
| Parametros totales | 16.400.384 (adaptador); modelo base no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en FP32 y el autor exige mantener LoRA y aritmetica residual en FP32 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors (`h3-base16-reverse-lora-v1.safetensors`), layout DiffSynth H3 / PEFT con QKV fusionada por cabeza e intercalada |

## Arquitectura y entrenamiento

El adaptador se inyecta sobre el transformador DiT del modelo base MiniMax-H3 (revision `42ed227ee7df40d41602854ae760620d6eb651fe`), concretamente en los modulos `attn.qkv_proj` y `attn.out_proj` de 50 bloques DiT y 2 bloques TokenRefiner. Usa rango 8 y alpha 8, con 208 tensores guardados en FP32. La QKV esta fusionada por cabeza e intercalada, un formato que los cargadores estandar de Diffusers y ComfyUI no interpretan necesariamente; cualquier conversion de layout debe dividir las filas B de Q/K/V por cabeza y duplicar A, preservando ambos bloques TokenRefiner.

El entrenamiento fue deliberadamente minimo: 12 clips, 64,125 segundos de material, 96 actualizaciones de un solo clip y tasa de aprendizaje 5e−5, con cada clip visto ocho veces con ruido cambiante. Se usaron dos clips de validacion disjuntos del material de trabajo y controles de generacion adicionales, pero no se empleo el corpus completo de captions disponible. El archivo publicado es el checkpoint de entrenamiento guardado sin modificar, no un archivo reentrenado ni negado: la inversion de signo se aplica en tiempo de inferencia sobre B o mediante una escala equivalente en runtime. Los medios de entrenamiento, captions, referencias de usuario y prompts privados no se distribuyen, y la release no concede derechos sobre los medios subyacentes.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) mediante el pipeline MiniMax-H3 FL2VA/Base con el adaptador cargado.
- Modificacion del comportamiento de atencion del DiT para reducir artefactos de malla local y dobles contornos en ciertos casos.
- Mejora observada de claridad estructural en un conjunto limitado de ejemplos de animacion, CG y accion real.
- Carga programatica mediante PEFT (`inject_adapter_in_model`) y mediante la API de `vflash` 0.5.6 (`AttentionAdapter` con rank y escala).
- Integracion en CLI de `vflash generate` con `--attention-adapter`, `--attention-adapter-rank 8` y `--attention-adapter-scale -1`.
- Desactivacion limpia: omitir `attention_adapter` restaura el comportamiento sin adaptar en un nuevo propietario del pipeline.
- Registro por resultado del alcance DiT-only, rango, precision residual FP32 y escala con signo.
- Soporte de peticiones seriales en un mismo propietario del pipeline (carga unica del adaptador).
- No dispone de tool calling, function calling, agentes, capacidades multilingues declaradas, vision, audio ni modo de razonamiento: es un adaptador de difusion para video.

## Casos de uso

- Limpieza selectiva de artefactos en animacion: aplicar el adaptador con escala −1,0 sobre el pipeline Base16 para reducir mallas locales y dobles contornos en secuencias cortas, verificando cada resultado manualmente porque el efecto no es universal.
- Prototipado de investigacion en adaptadores de atencion: usar el contrato de carga documentado para reproducir el experimento con la revision fijada del modelo base y medir el efecto de la escala con signo.
- Evaluacion comparativa de checkpoints: generar el mismo prompt con y sin `attention_adapter` en propietarios separados del pipeline para aislar la contribucion del LoRA.
- Integracion en pipelines de generacion image-to-video con `vflash` 0.5.6: cargar el adaptador una vez y servir peticiones seriales en un unico dispositivo SM89, registrando la escala aplicada en cada salida.
- Pruebas de conversion de formato: servir como caso de referencia para implementar la conversion de QKV fusionada por cabeza a formatos compatibles con otros cargadores, preservando los bloques TokenRefiner.
- Auditoria de provenance y licencias: emplear los metadatos (`training_only`, `quality_qualified=false`) y los archivos LICENSE/NOTICE como ejemplo de trazabilidad en releases experimentales.
- Docencia y divulgacion tecnica: ilustrar como un LoRA de rango 8 sobre atencion puede alterar la salida de un DiT sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta observaciones cualitativas en un piloto limitado (reduccion de artefactos de malla y dobles contornos, mejora parcial de claridad estructural), sin metricas cuantitativas ni comparaciones con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base MiniMax-H3 FL2VA/Base, cuyos requisitos no se detallan en la informacion proporcionada; el adaptador en si ocupa 65,6 MB.
- GPU: el autor especifica sesion nativa single-SM89 (arquitectura Ada Lovelace o superior de NVIDIA) para el contexto experimental de `vflash` 0.5.4 y para el pipeline completo de 0.5.6.
- Cabe en GPU de consumo: no confirmado; la restriccion SM89 no implica que el modelo base quepa en VRAM de consumo.
- Despliegue: `vflash` 0.5.6 (API Python y CLI), PEFT con DiffSynth (`7686e54d41d25c0e8ed5f1318acc23b6bb832654`), PyTorch. No se garantiza compatibilidad con cargadores estandar de Diffusers o ComfyUI sin conversion de layout.
- Latencia y throughput: no disponibles. El autor indica que el pipeline puede servir peticiones seriales, sin cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores comparables sobre MiniMax-H3 ni datos de rendimiento que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Estado experimental: metadatos `training_only=true` y `quality_qualified=false`; no es un adaptador cualificado para produccion.
- No es una solucion universal a fotogramas defectuosos; los artefactos en movimiento rapido persisten.
- Identidad facial, interaccion fisica, adherencia al prompt y audio no han superado ninguna cualificacion de calidad general.
- Entrenado con solo 12 clips y 64,125 segundos; el piloto mezcla animacion, CG y accion real y no es representativo de todas las tareas de video.
- La escala correcta es −1,0; usar +1,0 (direccion original de entrenamiento) degrada la calidad segun el piloto del autor.
- No negar simultaneamente A y B: cancela el cambio de signo. No aplicar ademas una escala de runtime de −1 si ya se ha plegado el signo en B.
- Mantener parametros LoRA y aritmetica residual en FP32; convertir todo el modelo adaptado a BF16 o fusionar en pesos BF16 altera el contrato numerico probado.
- El formato de QKV fusionada por cabeza puede no ser interpretado por cargadores estandar; requiere conversion explicita.
- No se distribuyen medios de entrenamiento, captions ni prompts, y la release no concede derechos sobre los medios subyacentes.
- Licencia `minimax-h3-community-license-agreement`: es necesario revisar el texto de LICENSE para condiciones de uso comercial, que no se detallan en la informacion disponible.
- Idiomas soportados no declarados.
- Riesgo de sesgo y alucinacion no evaluado en la informacion disponible; al ser un adaptador de difusion, el riesgo relevante es de artefactos visuales y deriva estilistica, no de fidelidad factual.

## Enlaces

- Hugging Face: https://huggingface.co/rockstarengine/vflash
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: LICENSE (incluido en el repositorio)
- Aviso legal: NOTICE (incluido en el repositorio)
- Contrato de carga: adapter.json (incluido en el repositorio)
- DiffSynth (commit referenciado): `7686e54d41d25c0e8ed5f1318acc23b6bb832654`
- Revision del modelo base: `42ed227ee7df40d41602854ae760620d6eb651fe`
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
