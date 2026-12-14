# rabitrabi/rabitrabi-Bilge-9B-GGUF

## Resumen

rabitrabi-Bilge-9B-GGUF es una conversión no oficial a formato GGUF del modelo BILGEM-AI/Bilge-9B-base, desarrollado originalmente por TÜBİTAK BİLGEM (el centro de investigación en informática e informática aplicada del Consejo de Investigación Científica y Tecnológica de Turquía). El autor de la conversión es el usuario de Hugging Face `rabitrabi`, que no tiene vinculación con TÜBİTAK ni con BİLGEM. El modelo original es un modelo base de 9.000 millones de parámetros, orientado principalmente al turco (con soporte secundario de inglés), y esta conversión permite ejecutarlo en herramientas de inferencia local como llama.cpp u Ollama.

El problema que resuelve esta conversión es la falta de soporte nativo del tokenizador de Bilge en llama.cpp: el modelo original emplea una regla de pre-tokenización propia (tipo `bilge`) que aún no está integrada en la rama principal de llama.cpp (existe una PR abierta, la 34397). Por eso la conversión ofrece dos familias de ficheros: los `uyumlu` ("compatibles"), que usan el pre-tokenizador `llama-bpe` estándar y funcionan en Ollama y llama.cpp sin parches, y los ficheros sin ese sufijo, que conservan la tokenización original pero requieren aplicar un parche a llama.cpp.

La relevancia actual es doble: por un lado, permite probar un modelo de lenguaje turco de tamaño medio en hardware de consumo (el autor reporta unos 18 tokens/s en una RTX 4050 Laptop de 6 GB con Q4_K_M); por otro, ilustra un caso práctico de cómo la falta de soporte de un tokenizador en el ecosistema de inferencia obliga a soluciones de compromiso (tokenización compatible con pérdida potencial de calidad) o a parches manuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, sin detalles publicados en la información proporcionada) |
| Parametros totales | 9B (según el nombre del modelo; el recuento de parámetros está sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (en dos variantes: compatible `uyumlu` y original con parche) |
| Idiomas soportados | turco (tr) e inglés (en) |
| Licencia | Bilge Community License 1.0 (`bilge-community-1.0`), con condiciones de uso aceptable y política de marca en `TRADEMARK.md` |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo original en la documentación proporcionada: no se detalla si es un transformer denso, MoE o híbrido, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF/DPO. Lo único verificable es que se trata de un modelo base (no instruido ni alineado para chat), que genera texto por continuación de la secuencia de entrada, y que su tokenizador emplea una regla de pre-tokenización propia denominada `bilge`, no presente en la rama principal de llama.cpp.

La innovación técnica destacable de esta conversión no está en el modelo sino en el proceso de cuantización: el autor verificó que los identificadores de token coinciden con el tokenizador original en 8 textos de muestra, y midió el impacto de la cuantización y del tokenizador compatible con la tarea Hellaswag-TR (200 preguntas, semilla 0, mediante `llama-perplexity --hellaswag`). Los resultados no muestran diferencias estadísticamente significativas entre F16, Q8_0 y Q4_K_M en esa muestra.

## Capacidades

- Generación de texto por continuación de secuencia: al ser un modelo base, no mantiene conversaciones ni responde a instrucciones en formato chat; funciona mejor con patrones como `Soru: … Cevap:` (pregunta/respuesta) que con fragmentos de frase sueltos.
- Razonamiento aritmético básico: en los ejemplos del autor resuelve correctamente una resta simple (5 − 2 = 3).
- Generación de código: produce secuencias tipo Fibonacci en los ejemplos mostrados, aunque sin garantías de corrección.
- Conocimiento factual limitado y con errores: el autor documenta que en la continuación sobre Atatürk generó información incorrecta (lo situó en un idadi de Estambul).
- Capacidades multilingües: turco como idioma principal e inglés como secundario; no se documentan otros idiomas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación con modelos turcos en hardware de consumo: con el fichero Q4_K_M compatible (5,5 GB) se puede cargar en una GPU de 6-8 GB y evaluar cualitativamente el comportamiento del modelo sin necesidad de infraestructura dedicada, tal como hizo el autor en una RTX 4050 Laptop.
- Evaluación comparativa de tokenizadores: los dos juegos de ficheros (compatibles y originales con parche) permiten medir empíricamente el impacto de la tokenización `llama-bpe` frente a la tokenización nativa `bilge` en tareas turcas, replicando el protocolo Hellaswag-TR del autor.
- Generación de texto en turco en pipelines por lotes: al ser un modelo base, encaja en tareas de continuación de texto (por ejemplo, completar plantillas documentales o titulares) donde no se requiere diálogo ni alineación.
- Prototipado de aplicaciones de completado con Ollama: la variante `uyumlu` se integra con un `Modelfile` mínimo y `ollama create`, lo que permite montar un servicio local de generación en minutos para pruebas de concepto.
- Investigación sobre cuantización: los datos de Hellaswag-TR publicados (66,0 % en F16, 66,0 % en Q8_0, 67,5 % en Q4_K_M original, 68,0 % en Q4_K_M compatible) sirven como punto de partida para estudiar la degradación por cuantización en modelos de 9B centrados en turco.
- Docencia y formación sobre el ecosistema GGUF: el caso ilustra con detalle el flujo de conversión, el problema de los pre-tokenizadores no soportados y el procedimiento de parcheo de llama.cpp, útil como material didáctico.

## Benchmarks y rendimiento

El autor publica una única medición, sobre 200 preguntas aleatorias (semilla 0) del conjunto BILGEM-AI/Hellaswag-TR, con `llama-perplexity --hellaswag` y la misma compilación parcheada de llama.cpp:

| Versión | Aciertos | Intervalo de confianza al 95 % |
|---|---|---|
| Pesos originales (F16 GGUF) | 66,0 % | 59–72 |
| Q8_0 (tokenización idéntica) | 66,0 % | 59–72 |
| Q4_K_M (tokenización idéntica) | 67,5 % | 61–74 |
| Q4_K_M (compatible `uyumlu`) | 68,0 % | 61–74 |

El propio autor advierte de que las diferencias no son significativas en esta muestra, que no constituye prueba de ausencia de pérdida y que no se midió la calidad del texto generado ni el Q8_0 compatible. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

En cuanto a velocidad, el autor reporta una única medición: aproximadamente 18 tokens/s con Q4_K_M compatible en Ollama sobre una RTX 4050 Laptop de 6 GB (77 % de uso de GPU), y 5,6 tokens/s con llama.cpp parcheado en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 GB para Q4_K_M y 9,6 GB para Q8_0 (tamaños de fichero indicados por el autor); F16 ocupa 18 GB. La VRAM real necesaria es algo superior al tamaño del fichero por el contexto y las estructuras de inferencia.
- GPU recomendadas: el autor valida Q4_K_M en una RTX 4050 Laptop de 6 GB; Q8_0 requiere GPUs de 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, A100, H100); F16 requiere 24 GB o más (RTX 3090/4090, A100 40 GB).
- Cabe en GPU de consumo: sí, Q4_K_M en GPUs de 6-8 GB y Q8_0 en GPUs de 12 GB o más.
- Opciones de despliegue: Ollama y llama.cpp (los ficheros `uyumlu` en versiones estándar; los demás solo con el parche `bilge-llama.cpp.patch` sobre el commit 7bc9394). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: ~18 tokens/s en RTX 4050 Laptop (6 GB, Q4_K_M compatible, Ollama, 77 % GPU) y ~5,6 tokens/s en CPU con llama.cpp parcheado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación se limita a características verificables:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| rabitrabi-Bilge-9B-GGUF (esta conversión) | 9B (sin verificar) | no disponible | tr, en | Bilge Community 1.0 | GGUF |
| BILGEM-AI/Bilge-9B-base (original) | 9B (sin verificar) | no disponible | tr, en | Bilge Community 1.0 | safetensors (presumible, no confirmado) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible otros modelos de 9B centrados en turco con los que establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Es un modelo base: no conversa ni sigue instrucciones; las respuestas pueden ser incorrectas o inventadas, como el propio autor documenta con el ejemplo de Atatürk.
- La conversión es no oficial: no está aprobada, probada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Los ficheros sin el sufijo `uyumlu` no cargan en Ollama, LM Studio ni llama.cpp estándar; requieren aplicar un parche manual y compilar llama.cpp en un commit concreto.
- Los ficheros `uyumlu` dividen de forma distinta algunos sufijos con apóstrofo del turco (por ejemplo, "Türkiye'de"), lo que puede degradar la calidad en esos puntos.
- El autor observó desviaciones de Q4_K_M respecto al original en detalles de 6 indicaciones cortas, y tanto en el original como en la cuantización se producen repeticiones y desviaciones del tema.
- El autor desaconseja `--repeat-penalty 1.1`: en sus pruebas corrompía respuestas numéricas y de código.
- La licencia Bilge Community 1.0 impone condiciones de uso aceptable y una política de marca (`TRADEMARK.md`); es necesario revisarlas antes de cualquier uso comercial.
- El recuento de parámetros (9B) procede del nombre del modelo y está sin verificar; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El alcance idiomático se limita a turco e inglés; no hay evidencia de rendimiento en castellano.
- No hay información sobre sesgos, contexto máximo ni comportamiento en producción a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rabitrabi/rabitrabi-Bilge-9B-GGUF
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Conjunto de evaluación Hellaswag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
- PR de soporte de Bilge en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34397
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
