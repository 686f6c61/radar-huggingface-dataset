# Xylolabs/Aion-1.0-Instruct-2.3B-GGUF

## Resumen

Aion-1.0-Instruct-2.3B-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo instructivo microsoft/Aion-1.0-Instruct-2.3B, publicada por Xylolabs para su uso con llama.cpp. El modelo base tiene 2.288.831.488 parámetros y está orientado a generación de texto conversacional en ocho idiomas (inglés, alemán, español, portugués, italiano, francés, chino y japonés). Esta versión GGUF permite ejecutar el modelo en hardware de consumo sin necesidad de GPU de gran capacidad, reduciendo el peso de los pesos desde 4,58 GB en BF16 hasta 0,66 GB en la cuantización más agresiva (IQ1_S).

La publicación incluye 18 variantes de cuantización (desde Q8_0 hasta IQ1_S) con métricas de fidelidad medidas frente a la referencia BF16 GGUF del modelo original: divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto held-out. Esta información detallada de degradación por cuantización es poco habitual y facilita elegir el compromiso entre tamaño y calidad.

El repositorio tiene 44.335 descargas y 5 likes en el momento de la consulta, con licencia MIT y soporte declarado para endpoints compatible. La relevancia actual reside en que permite desplegar un modelo instructivo multilingüe de 2.3B en portátiles, equipos de escritorio sin GPU dedicada o entornos con VRAM limitada, con un parche específico de llama.cpp y un fichero imatrix para mejorar las cuantizaciones de baja precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: microsoft/Aion-1.0-Instruct-2.3B; formato GGUF para llama.cpp) |
| Parametros totales | 2.288.831.488 (2,3B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de ejecución con `-c 32768`; no se especifica contexto máximo del modelo base) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); cuantizaciones de 2,44 GB (Q8_0) a 0,66 GB (IQ1_S) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base microsoft/Aion-1.0-Instruct-2.3B en la documentación proporcionada. Se trata de un modelo de 2.288.831.488 parámetros con pipeline de generación de texto y etiqueta conversacional, orientado a instrucciones. No consta si emplea atención completa, atención lineal, arquitectura híbrida o MoE. Los detalles de entrenamiento (volumen de tokens, composición del dataset, uso de RLHF/DPO o técnicas de alineación) no están disponibles en la información consultada.

Lo que sí está documentado es el proceso de cuantización: Xylolabs convirtió los pesos del modelo base a GGUF y generó 18 variantes con métodos K-quant e I-quant. El repositorio incluye un fichero de matriz de importancia (imatrix) de 4,90 MB y un parche para llama.cpp de 15,20 KB, lo que indica que las cuantizaciones de baja precisión (IQ*) se han calibrado específicamente con datos de importancia del modelo. Las métricas de fidelidad se midieron con contexto de 4096 tokens frente a la referencia BF16 GGUF.

## Capacidades

- Generación de texto conversacional en modo instructivo, con plantilla de chat procesada mediante el motor Jinja de llama.cpp (`--jinja` obligatorio).
- Multilingüismo en ocho idiomas: inglés, alemán, español, portugués, italiano, francés, chino y japonés.
- Ejecución en local mediante llama.cpp, con soporte para servidor compatible con API (endpoints compatible declarado en las etiquetas).
- Contexto de trabajo de 32.768 tokens en el ejemplo de servidor documentado.
- Cuantizaciones con matriz de importancia (imatrix) para preservar calidad en rangos de 3 y 2 bits.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistentes conversacionales en local: con 2,3B parámetros y cuantizaciones de 1,57 GB (Q4_K_M) o 2,44 GB (Q8_0), el modelo se puede servir en un portátil para conversaciones multi-turno sin conexión a internet, usando llama-server con `--jinja` y hasta 32.768 tokens de contexto.
- Generación de texto multilingüe en producción europea: al soportar español, francés, italiano, alemán y portugués, es adecuado para redacción asistida, resúmenes y respuestas en aplicaciones que necesitan varios idiomas dentro de la misma cuota de recursos.
- Prototipado de agentes y pipelines de prompting: la etiqueta `endpoints_compatible` y el servidor de llama.cpp permiten exponer el modelo con una API HTTP y conectarlo a frameworks de orquestación sin infraestructura GPU dedicada.
- Despliegue en entornos con VRAM limitada o solo CPU: las variantes IQ3_M (1,18 GB) e IQ2_M (0,93 GB) permiten ejecutar el modelo en dispositivos con 2-4 GB de RAM, aunque con pérdida de fidelidad documentada.
- Evaluación comparativa de cuantizaciones: el repositorio publica divergencia KL y acuerdo top-1 por cuantización, lo que sirve para estudios reproducibles sobre el impacto de la precisión en modelos pequeños.
- Aplicaciones embebidas o contenedores ligeros: una imagen Docker con llama.cpp b13433 y los pesos Q4_K_M (1,57 GB) cabe en despliegues modestos de CPU con resolución de consultas de texto sin GPU.
- Generación de contenido en chino y japonés en entornos sin acceso a servicios en la nube, aprovechando el soporte declarado de ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Lo que sí se publica es la fidelidad de cada cuantización frente a la referencia BF16 GGUF del modelo base, medida a contexto de 4096 tokens:

| Quant | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 2,44 GB | 0,00236 | 97,70 % | 0,00211 | 97,26 % |
| Q6_K | 2,03 GB | 0,00331 | 96,85 % | 0,00344 | 96,22 % |
| Q5_K_M | 1,77 GB | 0,00477 | 96,50 % | 0,00496 | 95,58 % |
| Q4_K_M | 1,57 GB | 0,00783 | 95,13 % | 0,00852 | 94,46 % |
| Q4_K_S | 1,40 GB | 0,01524 | 93,54 % | 0,01745 | 92,20 % |
| IQ4_NL | 1,38 GB | 0,01885 | 92,67 % | 0,02329 | 91,02 % |
| IQ4_XS | 1,28 GB | 0,02294 | 92,20 % | 0,02767 | 90,76 % |
| Q3_K_M | 1,24 GB | 0,03325 | 90,25 % | 0,03831 | 89,40 % |
| IQ3_M | 1,18 GB | 0,04651 | 89,34 % | 0,05640 | 86,48 % |
| IQ3_S | 1,12 GB | 0,06546 | 86,87 % | 0,08237 | 84,29 % |
| IQ3_XXS | 1,02 GB | 0,16194 | 79,71 % | 0,19076 | 77,57 % |
| Q2_K | 1,01 GB | 0,16771 | 80,12 % | 0,20806 | 76,24 % |
| IQ2_M | 0,93 GB | 0,22954 | 76,61 % | 0,28922 | 72,61 % |
| IQ2_S | 0,87 GB | 0,27904 | 74,24 % | 0,40083 | 67,77 % |
| IQ2_XS | 0,83 GB | 0,38747 | 71,14 % | 0,48294 | 65,39 % |
| IQ2_XXS | 0,79 GB | 0,54106 | 67,34 % | 0,70847 | 58,66 % |
| IQ1_M | 0,73 GB | 0,93242 | 58,04 % | 1,33573 | 45,94 % |
| IQ1_S | 0,66 GB | 1,89919 | 41,27 % | 2,52904 | 28,43 % |

El autor advierte que la divergencia KL de chat no se incluye porque su texto de prueba comparte elementos con el texto de calibración.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 0,66 GB (IQ1_S) y 2,44 GB (Q8_0) solo en pesos; añadir aproximadamente 0,5-1 GB extra para la caché KV con 32.768 tokens de contexto, según el modelo base.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc.) usando cuantizaciones Q4_K_M o superiores.
- También funciona en CPU: con GGUF y llama.cpp es viable ejecutar el modelo en procesadores modernos; las cuantizaciones IQ3_M o inferiores reducen la huella a menos de 1,2 GB de RAM.
- GPU profesionales: H100, A100 y L40S pueden servir fácilmente la cuantización Q8_0; el cuello de botella será el número de peticiones concurrentes, no la memoria.
- Opciones de despliegue: llama.cpp (versión b13433 o posterior), llama-server con `--jinja` obligatorio, y el parche `aion-llama.cpp.patch` incluido en el repositorio para compilaciones personalizadas.
- Latencia y throughput estimados: no disponibles en la información consultada.
- Requisito de versión: llama.cpp b13433 o posterior; las versiones anteriores pueden no reconocer esta arquitectura/plantilla o carecer del soporte necesario.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con clientes de API compatibles con OpenAI, pero no se documenta explícitamente el formato de la API.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base que permitan una comparación cuantitativa. La siguiente tabla resume las diferencias de formato y disponibilidad frente a otras alternativas de tamaño similar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-GGUF (este) | 2,3B | 32.768 (según ejemplo) | MIT | GGUF para llama.cpp | 18 cuantizaciones con KL y top-1 medidos |
| microsoft/Aion-1.0-Instruct-2.3B | 2,3B | no disponible | MIT | Pesos en BF16 (según referencia) | Modelo base original |
| Qwen2.5-1.5B-Instruct-GGUF | 1,5B | 32K | Apache 2.0 | GGUF | Alternativa popular pero con menos parámetros |
| Llama 3.2 1B Instruct GGUF | 1,2B | 128K | Llama 3.2 Community License | GGUF | Licencia más restrictiva; contexto mayor |
| Gemma 2 2B Instruct GGUF | 2,6B | 8K | Gemma Terms of Use | GGUF | Contexto menor; licencia con condiciones |

No hay información de rendimiento comparativo ni métricas de benchmark que permitan concluir cuál de estas alternativas es mejor; se requiere evaluación empírica propia.

## Limitaciones y advertencias

- Alucinación: al ser un modelo de 2,3B parámetros, la probabilidad de generar contenido incorrecto es mayor que en modelos de mayor escala; no se documentan evaluaciones específicas de factualidad.
- Riesgo de idiomas no europeos: el soporte de chino y japonés está declarado en las etiquetas, pero no se aportan benchmarks que lo respalden; conviene verificarlo con pruebas propias.
- Cuantizaciones extremas: las variantes IQ2, IQ1 y Q2_K presentan acuerdo top-1 inferior al 80 %, por lo que no son recomendables para tareas que requieran fidelidad al modelo original.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; copia en el fichero LICENSE del repositorio. Verificar la licencia del modelo base microsoft/Aion-1.0-Instruct-2.3B, que también consta como MIT.
- `--jinja` obligatorio para que la plantilla de chat se procese correctamente; sin esta opción las respuestas pueden perder formato de instructivo.
- Versión mínima de llama.cpp (b13433) fijada por el autor; versiones anteriores podrían no cargar las cuantizaciones IQ o el imatrix.
- No hay información sobre sesgos del modelo base ni sobre datos de entrenamiento.
- La divergencia KL de chat no se publica porque el texto de prueba comparte elementos con el de calibración, lo que impide validar la calidad en modo conversacional con los datos disponibles.
- El contexto máximo real del modelo base no está documentado; el uso de 32.768 tokens se infiere del ejemplo de servidor y debe validarse empíricamente.
- No están documentadas capacidades de tool calling o razonamiento multi-paso, por lo que no se recomienda su uso en pipelines de agentes sin pruebas previas.

## Enlaces

- [Hugging Face: Xylolabs/Aion-1.0-Instruct-2.3B-GGUF](https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF)
- [Modelo base: microsoft/Aion-1.0-Instruct-2.3B](https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B)
- [Guía de ejecución en Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-gguf/)
- [llama.cpp, versión b13433](https://github.com/ggml-org/llama.cpp/releases/tag/b13433)
- [Repositorio ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Fichero imatrix (Aion-1.0-Instruct-2.3B.imatrix.gguf)](https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/Aion-1.0-Instruct-2.3B.imatrix.gguf)
- [Parche llama.cpp (aion-llama.cpp.patch)](https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/aion-llama.cpp.patch)
- [Gráfica WikiText-2 KL por cuantización](https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/accuracy-mean-kl-dark.png)
- [Gráfica top-1 por cuantización](https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/accuracy-top1-dark.png)
