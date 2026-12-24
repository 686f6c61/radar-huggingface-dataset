# oahosoh/IWC-Qwen-27B-OW-V2-RP

## Resumen

IWC-Qwen-27B-OW-V2-RP es una variante de investigación de Qwen/Qwen3.8-27B publicada por el usuario oahosoh bajo el marco de trabajo que el autor denomina "In-Weight Computing" (IWC) y "weight-space programming". El modelo explora si los estados reversibles de los pesos de un modelo de lenguaje preentrenado de 27.000 millones de parámetros pueden transportar semántica de control computacional y participar en una ejecución de programa almacenado en varios pasos sin ajuste en línea.

El mecanismo consiste en un bucle mediado por un host: en cada paso del programa, el modelo predice la salida de la instrucción (WRITE 0-7 o HALT) y, para instrucciones que no son HALT, el siguiente contador de programa (NEXT 0-5). Un host determinista aplica el tensor congelado correspondiente y el modelo evalúa la siguiente decisión nativa en ese nuevo estado. El modelo no escribe directamente sus propios parámetros; el host gestiona la carga de estado, la iteración acotada a seis pasos, el registro de salidas y las comprobaciones de seguridad.

La relevancia es fundamentalmente investigadora: se trata de una vista previa de un mecanismo de ejecución en el espacio de pesos, no de un compilador de propósito general ni de un ordenador de hardware automodificable. El repositorio ocupa 1,1 GB y contiene seis archivos de tensores BF16 congelados (1.069.548.048 bytes), lo que indica que la publicación es un delta de pesos congelados sobre el modelo base, no el modelo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.8-27B; detalles específicos no disponibles) |
| Parámetros totales | No disponible (modelo base de 27B según el nombre; el repositorio publica un delta de 1,1 GB) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los tensores publicados están en BF16) |
| Idiomas soportados | Inglés (etiqueta `language: en` en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (seis archivos de tensores BF16 congelados, 1.069.548.048 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.8-27B, sobre el que se ha realizado un ajuste fino orientado a la ejecución de programas en el espacio de pesos. El mecanismo OW-V2 selecciona, para cada paso del programa, un estado de peso escribible W[PC] de entre seis puntos finales congelados. Los prompts de instrucción y de NEXT son fijos y contienen el mismo programa canónico. El modelo predice WRITE 0-7 o HALT (codificado como 8) y, en el caso de WRITE, también NEXT 0-5; el host carga W[NEXT] y continúa. Todas las ejecuciones están acotadas a seis pasos y los programas soportados tienen direcciones consecutivas 0-5.

No hay ajuste en línea ni compilador privado en el entorno de ejecución público. Se trata de un bucle de ejecución de estado de pesos dirigido por la salida del modelo y mediado por el host, no de una mutación autónoma de parámetros. La model card indica que los datos de entrenamiento, el número de tokens y el uso de RLHF/DPO no se detallan en la información proporcionada. Los resultados de desarrollo se midieron sobre una cohorte divulgada de 32 programas: el candidato original OW-V2 R17B completó 19/32 (59,375 %), el candidato conjunto R78-FIX1 completó 24/32 (75,000 %) y el candidato triple R80 completó 25/32 (78,125 %). El autor advierte explícitamente que se trata de progreso de desarrollo sobre la misma cohorte usada durante la optimización, no de una estimación independiente de generalización prospectiva.

## Capacidades

- Ejecución de programas almacenados de forma acotada: el modelo predice la salida de instrucción (WRITE 0-7 o HALT) y el siguiente contador de programa (NEXT 0-5) en un bucle mediado por el host de hasta seis pasos.
- Control computacional en pesos reversibles: los estados de peso congelados W[PC] actúan como puntos finales seleccionables por el host.
- Transiciones de estado no secuenciales: demostradas en el ejemplo público R1 según la model card.
- Controles causales y ejecución reversible: medidos para los programas divulgados y los ejemplos R1.
- Generación de texto y razonamiento general: heredados del modelo base Qwen/Qwen3.8-27B, aunque la model card no detalla capacidades específicas de tool calling, agentes o multilingüismo.
- Verificación reproducible: se proporcionan cuadernos públicos de verificación en CPU, repetición en GPU y un espacio en vivo con servicio A100.
- No se documentan capacidades de visión, audio, modo de pensamiento ni etiquetas think en la información disponible.

## Casos de uso

- Investigación sobre computación en el espacio de pesos: el modelo sirve para estudiar si los estados reversibles de un LLM preentrenado pueden transportar semántica de control y participar en ejecución multi-paso sin ajuste en línea, mediante los cuadernos de repetición GPU y el servicio público A100.
- Verificación reproducible de resultados: el cuaderno de verificación en CPU permite descargar y comprobar con SHA-256 los recibos de Public Trust R1 y regradar sin conexión los 32 casos archivados, sin GPU ni token de Hugging Face.
- Repetición independiente en GPU: el cuaderno GPU_REPLAY carga la release congelada en una GPU compatible (clase A100 80 GB, Python 3.12, al menos 100 GiB de disco libre) y repite los programas divulgados, los controles y las comprobaciones de reinicio.
- Estudio de controles causales: los trazados nativos, Zero, Wrong PC, Wrong NEXT y Native Repeat permiten analizar cómo cambia la decisión del modelo al alterar el estado de peso aplicado por el host.
- Docencia y divulgación técnica: el portal público y el cuaderno anónimo permiten inspeccionar trazas de ejecución sin GPU local ni token de cliente, lo que facilita explicar el mecanismo en cursos o seminarios de investigación.
- Evaluación de seguridad de bucles de ejecución mediados por host: el diseño con iteración acotada a seis pasos, comprobaciones de seguridad y ausencia de mutación autónoma de parámetros sirve como banco de pruebas para estudiar límites de control en sistemas de IA.
- No se recomienda su uso como asistente general de producción, generador de código ni sistema de atención al cliente, ya que la model card no documenta esas capacidades y el autor describe la publicación como una vista previa de investigación.

## Benchmarks y rendimiento

| Candidato | Finalización exacta de programa completo | Ámbito |
|---|---:|---|
| OW-V2 R17B original | 19/32 (59,375 %) | Puerta formal original: FAIL |
| R78-FIX1 (candidato conjunto) | 24/32 (75,000 %) | Cohorte de desarrollo previamente divulgada |
| R80 (candidato triple) | 25/32 (78,125 %) | Misma cohorte divulgada usada durante la optimización |
| Exportación R82 y lectura en frío | 6/6 archivos congelados | 1.069.548.048 bytes de tensores BF16 |

El candidato R80 ganó seis programas completados sobre R17B en esta cohorte (+18,75 puntos porcentuales). El autor advierte que este dato es progreso de desarrollo y no una estimación independiente de generalización prospectiva. La certificación R83/R84 no está establecida por esta release. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base es de 27B parámetros; los tensores publicados en este repositorio son un delta BF16 de 1,1 GB, pero la ejecución completa requiere cargar también el modelo base.
- GPU recomendadas: el cuaderno de repetición GPU indica clase A100 80 GB y al menos 100 GiB de disco libre. El servicio en vivo del autor utiliza una A100.
- Cabe en GPU de consumo: no disponible; no se documenta soporte para GPU de consumo como RTX 4090.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El despliegue previsto es mediante los cuadernos de verificación en CPU y repetición en GPU, y el espacio en vivo con servicio A100.
- Latencia y throughput estimados: no disponibles. La model card señala que la primera petición al servicio en vivo puede requerir carga en frío del modelo y que la disponibilidad alojada no está garantizada, con un tiempo de espera por inactividad de 15 minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IWC-Qwen-27B-OW-V2-RP | Base 27B (delta de 1,1 GB publicado) | No disponible | Ejecución de programas en el espacio de pesos (vista previa de investigación) | Apache-2.0 | Hugging Face, 0 descargas, 1 like |
| IWC-Qwen-27B-OW-V1 | Base 27B | No disponible | Control computacional en pesos reversibles; PC seleccionado por el host | No disponible en la información proporcionada | Release de investigación congelada separada en Hugging Face |
| Qwen/Qwen3.8-27B | 27B | No disponible | Modelo de lenguaje base | No disponible en la información proporcionada | Modelo base en Hugging Face |

La model card advierte que las estadísticas de decisión y de macro de programa de OW-V1 no son directamente comparables con la tasa de finalización exacta de programa completo de OW-V2, y que no se afirma superioridad sobre tareas arbitrarias ni sobre implementaciones alternativas.

## Limitaciones y advertencias

- Es una vista previa de investigación, no un compilador de propósito general, un ordenador de hardware automodificable ni una garantía de ejecución correcta de programas arbitrarios.
- Los resultados de la cohorte de desarrollo (25/32 en R80) se obtuvieron sobre la misma cohorte usada durante la optimización; no constituyen una estimación independiente de generalización.
- La certificación R83/R84 no está establecida por esta release.
- Los programas soportados están restringidos a direcciones consecutivas 0-5 y deben ser válidos dentro del lenguaje del controlador público; las ejecuciones están acotadas a seis pasos.
- El modelo no escribe directamente sus propios parámetros: la ejecución depende de un host determinista que aplica los tensores congelados.
- Solo se declara inglés como idioma (`language: en`); no hay información sobre otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinación en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial según los términos estándar, pero el autor no recomienda el uso en producción general dada la naturaleza de investigación y las limitaciones del mecanismo.
- La disponibilidad del servicio en vivo no está garantizada: puede estar dormido o pausado, con tiempo de espera por inactividad de 15 minutos, y el portal estático no realiza inferencia.
- El repositorio tiene 0 descargas y 1 like, lo que indica una adopción muy limitada y ausencia de validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V2-RP
- Portal de investigación público: https://huggingface.co/spaces/oahosoh/iwc-qwen-27b-ow-v2-portal
- Laboratorio GPU en vivo: https://huggingface.co/spaces/oahosoh/iwc-qwen-27b-ow-v2-rp
- Release congelada: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V2-RP/tree/1a6b36c9d84758b5b86bde0101096df877cd628d
- Evidencia Public Trust R1: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V2-RP/tree/cd12349dc6fc54ec099f77ad1cd8e006a6f7e5aa/evidence/public_trust_r1
- Cuaderno de verificación en CPU: https://huggingface.co/spaces/oahosoh/iwc-qwen-27b-ow-v2-portal/resolve/8bd5dcdc36d110f229b041ace98f08721e85c54e/CPU_VERIFY.ipynb
- Cuaderno de repetición en GPU: https://huggingface.co/spaces/oahosoh/iwc-qwen-27b-ow-v2-portal/resolve/8bd5dcdc36d110f229b041ace98f08721e85c54e/GPU_REPLAY.ipynb
- Cuaderno de repetición anónimo: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V2-RP/resolve/cd12349dc6fc54ec099f77ad1cd8e006a6f7e5aa/evidence/public_trust_r1/ANONYMOUS_REPLAY.ipynb
- Release OW-V1: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
