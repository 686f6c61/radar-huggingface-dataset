# webmp3/Sakura-Fara1.5-9B-GGUF

## Resumen
Sakura-Fara1.5-9B-GGUF es una cuantización comunitaria en formato GGUF del modelo microsoft/Fara1.5-9B, un agente de uso de ordenador (computer-use) especializado en navegación web que lee capturas de pantalla del navegador y emite llamadas a herramientas estructuradas. Está construido sobre la base Qwen3.5-9B con capacidad multimodal de entrada imagen y texto, y cuenta con 8.953.803.264 parámetros totales.

El repositorio, mantenido por webmp3 bajo la línea Sakura, ofrece tres ficheros GGUF de distinto tamaño (3,91 GiB, 4,84 GiB y 5,54 GiB) generados mediante una asignación mixta de códecs por tensor basada en sensibilidad medida con divergencia KL real, en lugar de reglas fijas de cuantización. Según el autor, esta técnica reduce la divergencia KL frente al modelo BF16 original entre un 18 % y un 40 % respecto a las cuantizaciones imatrix de bartowski de tamaño equivalente.

Es relevante para desarrolladores que quieran ejecutar el agente Fara1.5-9B en hardware con memoria limitada usando llama.cpp en su versión estándar, con todos los tipos de tensor compatibles con la pila oficial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B), agente computer-use con entrada imagen-texto |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ3_S, IQ4_XS, Q3_K, Q4_K, Q5_K (asignación mixta por tensor); proyector de visión en F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) + mmproj-Fara1.5-9B-f16.gguf para visión |

## Arquitectura y entrenamiento
El modelo base es Fara1.5-9B de Microsoft, un agente de uso de ordenador para navegación web construido sobre Qwen3.5-9B. Es multimodal: recibe capturas de pantalla del navegador junto con texto y emite llamadas a herramientas estructuradas para interactuar con la interfaz. El repositorio incluye el proyector de visión `mmproj-Fara1.5-9B-f16.gguf`, sin cambios respecto a la conversión F16 de bartowski. No se dispone de detalles sobre el entrenamiento original (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

La innovación del repositorio reside en la cuantización: el GGUF BF16 original y la matriz de importancia provienen de bartowski/Fara1.5-9B-GGUF; cada matriz grande se cuantiza con diez tipos candidatos (Q2_K a Q8_0) con `llama-quantize`, se estima el error por importancia y se escala por un factor de sensibilidad medido con divergencia KL real (moviendo grupos de tensores como proyecciones down del FFN, proyecciones value de atención o primeras y últimas capas). Un problema de mochila exacto selecciona un tipo por matriz para cada presupuesto de bytes, y el modelo final se ensambla sin recuantizar. Las normas, tensores pequeños y capas de multi-token-prediction permanecen en alta precisión.

## Capacidades
- Generación de texto y razonamiento en el contexto de tareas de navegación web.
- Comprensión de capturas de pantalla del navegador (entrada imagen-texto).
- Emisión de llamadas a herramientas estructuradas para controlar el navegador (computer-use).
- Ejecución de tareas multi-paso como agente supervisado.
- Capacidades conversacionales (tag `conversational`).
- Ejecución en llama.cpp con tipos de tensor estándar ggml.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso
- Automatización de pruebas de interfaz web: el agente lee capturas de la página y emite llamadas a herramientas para pulsar, escribir y navegar, integrándose en pipelines de QA end-to-end.
- Extracción estructurada de información desde páginas web: el modelo navega por listados o paneles y devuelve datos en formato de llamadas estructuradas, útil para scraping supervisado donde un selector CSS es frágil.
- Asistente de relleno de formularios: interpreta el formulario visible en la captura y genera las acciones de entrada de datos, adecuado para back-office sin integración API.
- Monitorización de flujos transaccionales en sandbox: el modelo sigue un proceso de compra o reserva dentro de un entorno aislado para verificar que el flujo funciona tras cada despliegue.
- Generación de scripts de automatización de navegador: el agente produce secuencias de acciones que un desarrollador puede revisar y convertir en Playwright o Selenium.
- Ejecución local en máquinas con poca memoria: las tres cuantizaciones permiten correr el agente en equipos con 4-6 GB de memoria para inferencia sin GPU de datacenter, útil en prototipos y pruebas de integración.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica métricas de fidelidad de cuantización (divergencia KL y perplejidad con `llama-perplexity`, 12 trozos de 512 tokens por texto):

| Cuantizacion | Origen | Tamaño | KLD en | KLD dev | KLD wiki | PPL en | Mismo token top (media) |
|---|---|---:|---:|---:|---:|---:|---:|
| Sakura-Fara1.5-9B-3.91GiB.gguf | este repo | 3,91 GiB | 0,0611 | 0,0600 | 0,1071 | 1,963 | 89,8 % |
| IQ3_XXS | bartowski (imatrix) | 3,98 GiB | 0,0937 | 0,0981 | 0,1662 | 1,993 | 88,0 % |
| Sakura-Fara1.5-9B-4.84GiB.gguf | este repo | 4,84 GiB | 0,0158 | 0,0171 | 0,0282 | 1,926 | 94,6 % |
| IQ4_XS | bartowski (imatrix) | 4,88 GiB | 0,0194 | 0,0224 | 0,0325 | 1,913 | 94,6 % |
| Q4_K_M | bartowski (imatrix) | 5,50 GiB | 0,0129 | 0,0131 | 0,0218 | 1,912 | 95,6 % |
| Sakura-Fara1.5-9B-5.54GiB.gguf | este repo | 5,54 GiB | 0,0082 | 0,0085 | 0,0114 | 1,918 | 96,4 % |

Referencia BF16: PPL en 1,901, dev 2,044, wiki 8,878. El autor advierte que pequeñas diferencias de KLD a tamaño similar no constituyen un ranking de calidad.

## Requisitos de hardware
- VRAM/memoria estimada para inferencia: aproximadamente 3,91 GiB (3,90 GiB, 3,74 bpw), 4,84 GiB (4,83 GiB, 4,64 bpw) y 5,54 GiB (5,53 GiB, 5,31 bpw) de pesos, más el proyector de visión F16 y la memoria de contexto y KV cache.
- GPU recomendadas: no disponible en la información proporcionada; cualquier GPU con capacidad suficiente para los pesos más la KV cache según longitud de contexto.
- Cabe en GPU de consumo: sí, las tres variantes caben en GPUs de 8 GB o superiores; la variante de 3,91 GiB es la opción para presupuestos ajustados de 6-8 GB.
- Opciones de despliegue: llama.cpp (todos los tipos de tensor son ggml estándar); tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sakura-Fara1.5-9B-GGUF (3,91/4,84/5,54 GiB) | 8.953.803.264 | no disponible | MIT | Hugging Face (webmp3) | Cuantización comunitaria; menor KLD que bartowski a tamaño similar |
| bartowski/Fara1.5-9B-GGUF (IQ3_XXS, IQ4_XS, Q4_K_M) | 8.953.803.264 | no disponible | MIT (modelo base) | Hugging Face (bartowski) | Cuantizaciones imatrix de referencia del mismo base |
| microsoft/Fara1.5-9B (BF16) | 8.953.803.264 | no disponible | MIT | Hugging Face (microsoft) | Modelo base oficial; mayor tamaño en memoria |

## Limitaciones y advertencias
- Cuantización comunitaria no oficial de Microsoft; el autor lo indica explícitamente.
- Las métricas publicadas son solo de divergencia KL y perplejidad en textos cortos; no hay evaluación en tareas downstream y no deben interpretarse como una medida de calidad de tarea.
- La cuantización siempre pierde calidad; el fichero más pequeño (3,91 GiB) es el que más pierde y el autor advierte de una pérdida visible.
- Fara está diseñado como agente de uso de ordenador; Microsoft recomienda ejecutarlo únicamente dentro de un sandbox con supervisión (MagenticLite) y describe comportamientos de seguridad (detenerse y preguntar antes de pagos, datos personales y acciones irreversibles).
- No se dispone de información sobre idiomas soportados ni longitud de contexto en los metadatos proporcionados.
- Riesgo de sesgo y alucinación: no disponible en la información proporcionada.
- La licencia MIT del repositorio cubre la cuantización; el modelo base también declara MIT, por lo que no se indican restricciones adicionales para uso comercial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Fara1.5-9B-GGUF
- Colección Sakura: https://huggingface.co/collections/webmp3/sakura-6aba73f6376c82b665cf2ea2
- Modelo base: https://huggingface.co/microsoft/Fara1.5-9B
- Cuantización de referencia: https://huggingface.co/bartowski/Fara1.5-9B-GGUF
