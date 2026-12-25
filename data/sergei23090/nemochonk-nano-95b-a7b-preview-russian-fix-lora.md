# sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA es un adaptador LoRA de rango 1 publicado por el usuario sergei23090 sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo Mistral 5 de arquitectura `mistral5` con nomenclatura de mezcla de expertos (95B totales, A7B activos, segun el nombre del modelo). El adaptador modifica exclusivamente la cabeza de salida (`lm_head`, tensor `output.weight`) para eliminar inserciones en idiomas extranos dentro de respuestas en ruso: palabras inglesas sueltas, mezclas de cirilico y latin, y caracteres de escrituras ajenas como CJK, arabe, persa, hebreo, devanagari o tailandes.

El adaptador no reentrena la red ni anade conocimiento: solo desplaza la distribucion de probabilidad en la cabeza de salida. Con rango 1 y `alpha` 0.8, el coste computacional adicional es despreciable y los tensores ocupan apenas 530 848 bytes en GGUF, lo que lo hace interesante como correccion quirurgica de calidad linguistica en despliegues en ruso sin tocar los pesos del modelo base.

Su relevancia practica radica en que resuelve un problema frecuente de los modelos multilingues de gran tamano: la contaminacion cruzada de escrituras en la generacion. Al limitar el cambio a `lm_head`, el adaptador es facil de fusionar con `merge_and_unload()` o de inyectar en el tensor `output.weight` en motores de inferencia que no soportan LoRA con `mistral5`, como Basalt en la version probada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base Mistral 5 (arquitectura `mistral5`, moe segun nombre A7B) |
| Parametros totales | No disponible (adaptador: rango 1 sobre `lm_head`; recuento del repo sin verificar) |
| Parametros activos | No disponible (el nombre del base indica A7B: 7B activos) |
| Longitud de contexto | 65 536 tokens segun la validacion del autor sobre el base |
| Tipos de cuantizacion | Adaptador en F16 (GGUF y safetensors); validado sobre base cuantizado IQ3_S (`.basalt`) |
| Idiomas soportados | ruso, ingles |
| Licencia | mistral-5-ecosystem-open-weight-license (same terms que el base) |
| Formato de pesos | safetensors (PEFT), GGUF (adaptador LoRA F16) |

## Arquitectura y entrenamiento

El adaptador es una LoRA estandar de PEFT con `target_modules = ["lm_head"]`, rango `r = 1` y `lora_alpha = 0.8`. Los tensores del adaptador son `output.weight.lora_a` de forma `[3072, 1]` y `output.weight.lora_b` de forma `[1, 262144]`, lo que confirma una salida de 262 144 tokens y una dimension oculta de 3072. No se modifica ninguna otra parte del modelo base: capas, expertos, embeddings y demas pesos permanecen identicos. La model card no documenta el proceso de entrenamiento del adaptador (dataset, pasos, optimizador ni funcion de perdida); solo describe su efecto sobre la distribucion de salida.

El modelo base es un Mistral 5 con nombre NemoChonk-Nano-95B-A7B-Preview, etiquetado con la arquitectura `mistral5` y con un patron de mezcla de expertos de 95B totales y 7B activos segun su nomenclatura. La model card no proporciona detalles del entrenamiento del base (tokens, composicion del dataset, RLHF/DPO) ni innovaciones tecnicas especificas como decodificacion especulativa o attention lineal. La comprobacion del autor sobre el adaptador se realizo con el base cuantizado a IQ3_S en formato `.basalt`, con contexto de 65 536 tokens y vision desactivada, lo que indica que el base dispone de capacidad multimodal, aunque no se documenta en detalle.

## Capacidades

- Generacion de texto en ruso con supresion de inserciones en idiomas y escrituras ajenas.
- Preservacion de terminos tecnicos frecuentes en ingles (`API`, `CPU`, `GPU`, `CUDA`, `Python`, `HTML`, `JSON`, comandos LaTeX) dentro de texto en ruso.
- Generacion de codigo en bloques delimitados y formulas matematicas LaTeX sin degradacion.
- Generacion de respuestas normales en ingles sin distorsion.
- Soporte de modo de razonamiento (`thinking` activado en las pruebas del autor, con bloques de razonamiento en 12 respuestas).
- Funciona como adaptador PEFT sobre el base, fusionable con `merge_and_unload()` o inyectable en `output.weight`.
- Soporte multimodal heredado del base (vision), aunque desactivado en las pruebas documentadas.
- No hay datos documentados sobre tool calling, function calling, capacidades de agente o uso de contexto largo mas alla de la validacion a 65 536 tokens.

## Casos de uso

- Atencion al cliente en ruso: el adaptador elimina palabras inglesas espurias y caracteres de escrituras ajenas en respuestas generadas, evitando respuestas contaminadas en produccion, especialmente con contexto de 65 536 tokens para hilos largos.
- Traduccion y redaccion tecnica ru-en: al suprimir mezclas de cirilico y latin y preservar terminos tecnicos en ingles, es adecuado para documentacion tecnica en ruso con terminologia especializada.
- Generacion de codigo asistida en ruso: explicaciones en ruso con bloques de codigo intactos, util en asistentes de programacion dirigidos a desarrolladores rusohablantes.
- Extraccion y normalizacion de texto para busqueda: modelos desplegados en pipelines de indexacion en ruso pueden beneficiarse de salidas sin caracteres de scripts extranos que corrompen indices.
- Chatbots con modo razonamiento: la validacion con `thinking` activo demuestra compatibilidad con flujos donde el bloque interno de razonamiento puede estar en ingles y la respuesta final en ruso.
- Educacion y tutoria en ruso: explicaciones de matematicas con formulas LaTeX y terminos tecnicos conservados, sin contaminacion de otros alfabetos.
- Despliegue de bajo coste: al ser rango 1 y de 530 KB, se puede anadir a un despliegue existente del base en vLLM o llama.cpp sin recalibrar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona un parcial de `langleak-bench 0.6.0` (`--quick --langs ru`, 6 respuestas en ruso y 6 controles):

| Metrica | Resultado |
|---|---:|
| script-level o broken | 0 / 6 |
| + foreign words | 0 / 6 |
| thread rule | 0 / 6 |
| controles code / language / names / tools | 1/1, 2/2, 1/1, 2/2 |
| truncado por limite de tokens | 0 |
| thinking | ON (12 respuestas con reasoning) |

El autor indica que el run es parcial (faltan 109 solicitudes) y no debe compararse con filas completas del ranking. Servidor identificado como `basalt 0.11.0` en modo `llama`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma concreta; el adaptador anade apenas 530 KB y solo afecta a `lm_head`. El requisito real depende del modelo base NemoChonk-Nano-95B-A7B (95B totales; el nombre indica A7B activos, pero el recuento no esta verificado).
- GPU recomendadas: no disponible; por el tamano total del base (95B) no cabe en GPU de consumo sin cuantizacion agresiva o offload.
- Cabe en GPU de consumo: no disponible; depende del base y de la cuantizacion (el autor uso IQ3_S, lo que reduce considerablemente la huella, pero no se documentan cifras de VRAM).
- Opciones de despliegue: PEFT con `merge_and_unload()` sobre transformers; Basalt v0.11.0 (el autor indica que `--lora` para `mistral5` no esta soportado y que el adaptador debe inyectarse en `output.weight` offline); motores que soporten LoRA para `mistral5`; GGUF compatible con llama.cpp si se fusiona.
- Latencia y throughput: no disponibles; el coste del adaptador sobre `lm_head` es minimo pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA | 95B base (A7B segun nombre); adaptador rango 1 | 65 536 | mistral-5-ecosystem-open-weight-license | Correccion de escrituras en ruso via `lm_head` | Hugging Face (PEFT + GGUF) |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B (A7B segun nombre) | 65 536 | mistral-5-ecosystem-open-weight-license | Modelo base Mistral 5 multimodal | Hugging Face |
| Otros ajustes LoRA para limpieza linguistica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de alternativas comparables de la misma categoria (adaptadores de correccion linguistica sobre Mistral 5). La comparativa se limita al base y a categorias genericas sin cifras.

## Limitaciones y advertencias

- La LoRA no reentrena el modelo ni anade conocimiento: solo cambia la distribucion de tokens en la salida.
- Puede suprimir palabras inglesas raras, nombres propios y terminos tecnicos que no forman parte del conjunto tecnico frecuente cuando se generan en contexto ruso.
- En contexto ruso se suprimen intencionadamente otros idiomas y escrituras; el adaptador no esta pensado para generar en idiomas distintos del ruso y el ingles.
- El idioma del razonamiento interno no se controla: el bloque de etiquetas think puede estar en ingles; solo el texto final se corrige.
- La validacion se realizo sobre una version cuantizada IQ3_S (`.basalt`) y en consultas individuales; el comportamiento puede variar en otras cuantizaciones.
- No se garantiza la ausencia total de fugas linguisticas en todos los prompts.
- En Basalt v0.11.0-ada.2 el soporte de `--lora` para `mistral5` no esta disponible: hay que fusionar o inyectar el adaptador manualmente.
- La licencia impone las condiciones de Mistral 5 Ecosystem Open-Weight License; deben revisarse las restricciones de uso comercial de dicha licencia aplicables al base y al adaptador.
- Recuento de descargas 0 y repo sin verificar: se trata de una publicacion muy reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: `LICENSE.md` dentro del repositorio
- No se encontraron otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
