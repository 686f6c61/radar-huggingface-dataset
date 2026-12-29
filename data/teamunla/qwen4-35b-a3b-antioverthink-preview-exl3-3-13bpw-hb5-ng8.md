# TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-3.13bpw-hb5-ng8

## Resumen

Qwen4-35B-A3B-AntiOverthink-Preview-exl3-3.13bpw-hb5-ng8 es una cuantizacion en formato ExLlamaV3 (EXL3) del modelo TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16, publicada por TeamUNLa (Comunidad de Sistemas de la UNLa). El modelo base es un ajuste fino de tipo MoE orientado a reducir el exceso de razonamiento (overthinking) del modelo original Qwen4-35B-A3B, es decir, a evitar que los bloques de razonamiento (etiquetas think) se alarguen innecesariamente.

La variante ocupa 37,2 GB en el repositorio y emplea una cuantizacion no uniforme de 3,13 bits por peso (esquema hb5-ng8) asignada tensor a tensor para preservar la capacidad de razonamiento en un tamano reducido. El autor declara que el modelo base tiene 35B parametros totales y unos 3B activos por token, mas una cache de embeddings n-gram de 20B parametros y 2B de cabezas MTP.

Es relevante porque permite ejecutar un modelo MoE de 35B en equipos domesticos: el autor indica 8 GB de VRAM minima con offloading de capas y expertos a RAM y unos 24 GB de memoria total recomendada. La version es preliminar (Preview) y el autor anuncia una v1.0 con mejoras en el ajuste, la plantilla de chat, las cabezas MTP y un modelo borrador DFlash dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (texto a texto); familia qwen4_moe |
| Parametros totales | 35B declarados por el autor (mas 20B de embeddings n-gram y 2B de MTP); recuento sin verificar |
| Parametros activos | ~3B por token (declarado por el autor; recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3, 3,13 bpw, esquema hb5-ng8 con asignacion no uniforme de bits por tensor |
| Idiomas soportados | Espanol (es) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ExLlamaV3 (EXL3) en safetensors |

Datos adicionales del repositorio: tamano total 37,2 GB; tamano de descarga declarado 33,1 GB; biblioteca exllamav3; pipeline text-generation; modelo base TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16 (relacion quantized).

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B parametros totales y aproximadamente 3B activos por token. La model card anade dos componentes propios: una cache de embeddings n-gram de 20B parametros, que puede leerse desde disco durante la inferencia, y 2B de parametros correspondientes a cabezas MTP (multi-token prediction). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el ajuste empleo RLHF o DPO.

El ajuste AntiOverthink parte del trabajo de harness-hub en Qwen4-35B-A3B-opencode-adapted-xhigh-preview y reduce significativamente la tendencia del modelo original a extender innecesariamente los bloques de razonamiento (etiquetas think). La cuantizacion se realizo con ExLlamaV3 usando una asignacion no uniforme de bits por tensor, orientada a maximizar la velocidad sin sacrificar calidad. La model card menciona que la v1.0 prevista incorporara mejoras en la plantilla de chat, las cabezas MTP y un borrador DFlash dedicado.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento explicito en modo thinking, con bloques de razonamiento (etiquetas think) cuya extension se ha limitado mediante el ajuste AntiOverthink.
- Razonamiento de varios pasos orientado a uso como agente, segun la recomendacion del autor de levantarlo con TabbyAPI como servidor local compatible con la API de OpenAI para usarlo en VS Code y otros IDE.
- Capacidades multilingues limitadas a espanol e ingles.
- Capacidades de codigo y matematicas: no se documentan explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Vision y audio: no disponibles; el pipeline es de texto.

## Casos de uso

- Asistente de programacion en IDE: el autor recomienda servir el modelo con TabbyAPI, que expone una API compatible con OpenAI, lo que permite conectarlo como agente en VS Code y otros editores con una VRAM minima de 8 GB.
- Ejecucion local en PC domestica: el modelo esta disenado para ejecutarse en equipos de consumo con 8 GB de VRAM y unos 24 GB de memoria total, repartiendo capas y expertos entre GPU y RAM, lo que habilita asistentes personales sin dependencia de la nube.
- Herramientas de linea de comandos y scripts: se descarga con la CLI de Hugging Face y se carga con la biblioteca exllamav3, adecuada para utilidades locales de generacion y resumen.
- Agentes con razonamiento acotado: al reducir el tiempo gastado en bloques de pensamiento, es adecuado para flujos de varios pasos donde la latencia del razonamiento extenso es un cuello de botella.
- Atencion en espanol: con soporte de es y en, sirve para generacion de respuestas y documentos en espanol con un ajuste pensado para respuestas mas directas.
- Evaluacion e investigacion de tecnicas anti-overthinking: al ser una Preview publica bajo Apache-2.0, es util para comparar el efecto del ajuste frente al modelo base BF16 y frente a otras cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM minima recomendada: 8 GB, repartiendo capas y expertos entre VRAM y RAM.
- Memoria total recomendada (VRAM + RAM): unos 24 GB.
- Tamano en disco: 37,2 GB de repositorio (33,1 GB de descarga declarados). La cache de embeddings n-gram de 20B parametros puede leerse desde disco en tiempo de ejecucion, pero debe residir en SSD; los discos mecanicos no tienen latencia suficiente para busquedas aleatorias en tiempo real.
- GPU compatibles: en CUDA, cualquier GeForce GTX 10 o posterior con VRAM suficiente (segun el autor); en ROCm, serie RX 7000 y posteriores, con RX 6800 y superiores de la serie RX 6000 como probables pero no probadas; las GPU Intel no estan soportadas.
- Opciones de despliegue: TabbyAPI (servidor compatible con OpenAI, solo APIs CUDA y ROCm) y la biblioteca exllamav3. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Parametros de muestreo recomendados: temperature=0.75, top_p=0.95, top_k=20, min_p=0.0, presence_penalty=0.6.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AntiOverthink-Preview-exl3-3.13bpw-hb5-ng8 | 35B totales, ~3B activos (declarados) | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face (EXL3) |
| TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16 | 35B totales, ~3B activos (declarados) | No disponible | Sin benchmarks publicados en esta ficha | Apache-2.0 (modelo base) | Hugging Face (BF16) |
| harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview | 35B totales, ~3B activos (declarados) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face |

La diferencia principal frente al BF16 es el formato y el tamano: la variante EXL3 reduce el repositorio a 37,2 GB y permite ejecucion en GPU de consumo con offloading. El modelo de harness-hub es el punto de partida del ajuste AntiOverthink.

## Limitaciones y advertencias

- Version preliminar (Preview): el autor advierte que el ajuste, la plantilla de chat y las cabezas MTP mejoraran en una v1.0 futura, por lo que no es aconsejable para produccion sin validacion.
- Requiere almacenamiento SSD para la cache de embeddings n-gram; en disco mecanico la inferencia no es viable en tiempo real.
- Compatibilidad restringida a ExLlamaV3 y TabbyAPI (CUDA y ROCm); no hay soporte documentado para otros runners y las GPU Intel no estan soportadas.
- El recuento de parametros no esta verificado por la plataforma; las cifras de 35B, ~3B activos, 20B de embeddings n-gram y 2B de MTP proceden del autor.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de idioma: solo se declaran espanol e ingles.
- Licencia Apache-2.0: permite uso comercial, pero al ser un ajuste derivado de un modelo Qwen y del trabajo de harness-hub, conviene revisar las condiciones de los modelos base.
- Sin benchmarks publicados ni metricas de latencia o throughput, la evaluacion de calidad debe hacerse mediante pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-3.13bpw-hb5-ng8
- Modelo base BF16: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16
- Punto de partida del ajuste: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- Indice de modelos de TeamUNLa: https://huggingface.co/TeamUNLa/LLMs-UNLa
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
