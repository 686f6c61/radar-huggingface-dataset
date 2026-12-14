# toriset/Qwen4-35B-A3B-Lite-DFlash2-EXL3-3.0bpw

## Resumen

Qwen4-35B-A3B-Lite-DFlash2-EXL3-3.0bpw es un modelo borrador (drafter) de decodificación especulativa, no un modelo de lenguaje autónomo. Lo publica el usuario toriset en Hugging Face como cuantización EXL3 a 3,0 bits por peso del borrador DFlash2 asociado a la familia Qwen4, concretamente al modelo base RadixArk/Qwen4-35B-A3B-Dflash2. Su función es proponer tokens candidatos que el modelo principal Qwen4-35B-A3B valida durante la generación, acelerando la decodificación sin alterar la distribución de salida del modelo grande.

El artefacto ocupa 148,2 MB en disco con 3,00 bpw almacenados y está calibrado de forma estricta para el cuantizado toriset/Qwen4-35B-A3B-EXL3-Lite. Según el autor, otros cuantizados del mismo modelo pueden presentar una tasa de aceptación de borrador y una velocidad de decodificación notablemente inferiores. En su banco de pruebas sobre una RTX 4080 SUPER con exl3x alcanza 265,8 tokens por segundo con una aceptación del 33,29 %, frente a los 264,9 tok/s y 33,85 % de la variante K6 de 6,0 bpw.

La relevancia de esta ficha es acotada: no sirve para generar texto por sí mismo, sino como componente de un pipeline ExLlamaV3 con decodificación especulativa. El ahorro principal que introduce esta build es de espacio en disco, no de VRAM, tal como advierte el autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa (DFlash2) cuantizado en EXL3; arquitectura interna del transformer base no detallada en la informacion disponible |
| Parametros totales | 96.682.752 segun metadatos del Hub (aproximadamente 96,7 M) |
| Parametros activos | no disponible (no se confirma que sea MoE; el sufijo A3B del modelo base sugiere mezcla de expertos, pero no hay datos del borrador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,0 bits por peso (3,00 stored bpw); existe variante K6 a 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa de la familia DFlash2, destilado o entrenado para predecir secuencias de tokens que el modelo principal Qwen4-35B-A3B verifica en paralelo. La model card no detalla la arquitectura interna del borrador (número de capas, dimensión oculta, mecanismo de atención) ni los datos de entrenamiento, el número de tokens utilizados o si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica si el borrador emplea atención lineal, decodificación multi-token u otra innovación concreta más allá de su función como drafter.

La innovación destacable es el propio esquema de decodificación especulativa: el borrador propone tokens y el modelo principal los acepta o rechaza, de modo que se reduce el número de pasos de decodificación del modelo grande. La cuantización EXL3 a 3,0 bpw reduce el tamaño del borrador hasta 148,2 MB, lo que permite mantenerlo residente junto al modelo principal sin presión adicional significativa de VRAM. El autor indica que esta build está calibrada específicamente para el cuantizado Lite del modelo principal y que el uso con otros cuantizados degrada la aceptación y la velocidad.

## Capacidades

- No es un modelo de lenguaje autónomo: no genera texto de forma independiente ni responde a instrucciones por sí mismo.
- Propuesta de tokens candidatos para decodificación especulativa sobre Qwen4-35B-A3B.
- Aceleración de la decodificación del modelo principal mediante verificación paralela de tokens.
- Integración con exl3x y con ExLlamaV3 1.7.0 mediante el script unpack.py incluido.
- Soporte de decodificación especulativa calibrada para el cuantizado toriset/Qwen4-35B-A3B-EXL3-Lite.
- No se documentan capacidades de tool calling, agentes, visión, audio, modo thinking ni multilingüismo propias del borrador.
- No se documenta soporte de function calling ni razonamiento multi-paso más allá de la función de borrador.

## Casos de uso

- Aceleración de inferencia en producción: desplegar el borrador junto al modelo principal Qwen4-35B-A3B en ExLlamaV3 para reducir la latencia de decodificación en servicios de generación de texto, aprovechando la verificación especulativa de tokens.
- Servidores de chat con requisitos de baja latencia: usar el borrador para sostener velocidades de decodificación de aproximadamente 265 tok/s en una RTX 4080 SUPER, adecuado para asistentes conversacionales que necesitan respuestas rápidas.
- Despliegue en GPUs de consumo: al ocupar solo 148,2 MB, el borrador cabe en la misma GPU que el modelo principal cuantizado sin desplazar el presupuesto de VRAM del modelo grande.
- Entornos con almacenamiento limitado: la build de 3,0 bpw reduce el espacio en disco frente a la variante K6 de 456,6 MB, útil en contenedores o imágenes de despliegue con cuotas estrictas.
- Evaluación de pipelines de decodificación especulativa: comparar la aceptación (33,29 %) y la velocidad (265,8 tok/s) de esta build con la variante K6 para decidir el equilibrio entre tamaño y rendimiento.
- Investigación sobre cuantización de borradores: estudiar cómo la calibración a un cuantizado concreto del modelo principal afecta a la tasa de aceptación del drafter en configuraciones ExLlamaV3.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos sobre una RTX 4080 SUPER con exl3x y 84 peticiones muestreadas por build, excluyendo los prompts de calibración:

| Build | Tamano | Decode tok/s | Aceptacion |
|---|---:|---:|---:|
| Esta build (3,0 bpw) | 148,2 MB | 265,8 | 33,29 % |
| K6 (6,0 bpw) | 456,6 MB | 264,9 | 33,85 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es coherente con la naturaleza del artefacto: es un borrador, no un modelo evaluable de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 148,2 MB para el borrador, que se suma a la VRAM del modelo principal Qwen4-35B-A3B cuantizado.
- GPU recomendadas: el autor valida el rendimiento en una RTX 4080 SUPER; cualquier GPU compatible con ExLlamaV3 y con VRAM suficiente para el modelo principal más el borrador debería servir.
- Cabe en GPU de consumo: sí, el borrador por sí solo ocupa 148,2 MB; el límite real lo impone el modelo principal.
- Opciones de despliegue: exl3x con un cargador consciente del selector Q3; ExLlamaV3 1.7.0 requiere ejecutar `python unpack.py ./expanded` en la carpeta descargada (necesita PyTorch y safetensors) y usar `./expanded` como borrador DFlash2.
- Latencia y throughput: 265,8 tok/s de decodificación con 33,29 % de aceptación en RTX 4080 SUPER con exl3x, según el autor.

## Comparativa con modelos similares

| Modelo | Tamano | bpw | Decode tok/s | Aceptacion | Licencia |
|---|---:|---:|---:|---:|---|
| Esta build | 148,2 MB | 3,0 | 265,8 | 33,29 % | Apache 2.0 |
| toriset/Qwen4-35B-A3B-DFlash2-EXL3-6.0bpw (K6) | 456,6 MB | 6,0 | 264,9 | 33,85 % | Apache 2.0 |

No se dispone de información sobre otros borradores de decodificación especulativa comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje independiente: usarlo como modelo principal produce resultados sin sentido.
- Calibración estricta: solo está ajustado para toriset/Qwen4-35B-A3B-EXL3-Lite; con otros cuantizados del mismo modelo la aceptación y la velocidad pueden caer de forma significativa.
- El ahorro principal frente a la variante K6 es de espacio en disco, no de VRAM, según el autor.
- Requiere un cargador exl3x consciente del selector Q3 o, con ExLlamaV3 1.7.0 estándar, un paso previo de desempaquetado con unpack.py.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas propias, ya que el artefacto no genera contenido de forma autónoma.
- Licencia Apache 2.0: permite uso comercial, pero el comportamiento del borrador depende del modelo principal y de su cuantizado, cuyas condiciones deben verificarse por separado.
- Sin descargas ni likes en el momento de la consulta, y creado en diciembre de 2026: ecosistema muy reciente y con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/toriset/Qwen4-35B-A3B-Lite-DFlash2-EXL3-3.0bpw
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Cuantizado principal calibrado: https://huggingface.co/toriset/Qwen4-35B-A3B-EXL3-Lite
- Variante K6 del borrador: https://huggingface.co/toriset/Qwen4-35B-A3B-DFlash2-EXL3-6.0bpw
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
