# Supernovallc/Supernova-Atom-Developer-SFT-1

## Resumen

Supernova-Atom-Developer-SFT-1 es un modelo de lenguaje de tipo decoder-only Transformer desarrollado por Supernova AI and Software Foundations (organización Supernovallc) como parte de la familia Atom. Se trata de la etapa SFT-1 (supervised fine-tuning) del modelo base Supernova-Atom-Developer, orientada a instrucciones y tareas de programación. Su tamaño es muy reducido: 8.916.224 parámetros totales, con una dimensión oculta de 256, 6 capas y una ventana de contexto máxima de 512 tokens.

El modelo se presenta explícitamente como un lanzamiento de investigación experimental, no como un asistente de programación de propósito general fiable. La model card reconoce que los resultados en la mayoría de lenguajes son inconsistentes y que solo la generación básica de TypeScript mostró resultados prometedores en las pruebas cualitativas iniciales. Emplea un tokenizador propio con vocabulario de 16.000 tokens y una arquitectura con RoPE, RMSNorm, SwiGLU y embeddings atados.

Su relevancia actual es limitada y de carácter exploratorio: sirve como banco de pruebas de bajo coste para estudiar instruction following en modelos minúsculos y para experimentar con arquitecturas compactas. No está pensado para producción ni para sustituir a asistentes de código establecidos. El estado de licencia de los pesos está bajo revisión según el propio autor, por lo que no debe asumirse Apache-2.0 para los pesos entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer |
| Parametros totales | 8.916.224 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 declarada en metadatos, pero la model card indica que el estado de licencia de los pesos está bajo revisión y no debe asumirse Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors), con implementación propia en modeling_atom.py |
| Dimensión oculta | 256 |
| Capas del transformer | 6 |
| Cabezas de atención | 8 |
| Dimensión intermedia | 704 |
| Tamaño de vocabulario | 16.000 |
| Codificación posicional | RoPE |
| Normalización | RMSNorm |
| Feed-forward | SwiGLU |
| Embeddings | atados (tied) |
| Tokenizador | propio (tokenizer.json) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only compacto con 6 capas, dimensión oculta de 256, 8 cabezas de atención y dimensión intermedia de 704 en el bloque feed-forward con activación SwiGLU. Utiliza RMSNorm para la normalización, RoPE como codificación posicional y embeddings atados entre la capa de entrada y la cabeza de lenguaje (lm_head), lo que reduce el recuento de parámetros. La ventana de contexto máxima es de 512 tokens y el vocabulario es de 16.000 tokens con un tokenizador propio.

El modelo es la etapa SFT-1 de instrucciones del modelo base Supernova-Atom-Developer. Según la model card, el ajuste supervisado se realizó con un pipeline de entrenamiento gestionado internamente, pero la selección de datos, el preprocesamiento y los procedimientos internos no se divulgan públicamente. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La evaluación cualitativa inicial cubrió Python, Rust, TypeScript, JavaScript, Julia, Bash, C#, Ruby, Java, Go, C++, SQL y Cypher, con resultados prometedores solo en TypeScript básico y resultados inconsistentes en el resto.

## Capacidades

- Generación de texto e instrucciones en inglés, con formato de prompt `### Instruction:` / `### Response:`.
- Generación de código en múltiples lenguajes (Python, Rust, TypeScript, JavaScript, Julia, Bash, C#, Ruby, Java, Go, C++, SQL, Cypher), aunque de forma inconsistente.
- Mejor rendimiento relativo observado en generación básica de TypeScript según las pruebas del autor.
- Decodificación autoregresiva con muestreo por temperatura y top-p (ajustes sugeridos: temperatura 0,1, top-p 0,95, máximo 256 tokens nuevos).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (no visión, no audio).
- Sin modo de razonamiento explícito (thinking mode).
- Capacidad multilingüe limitada al inglés como idioma declarado.

## Casos de uso

- Experimentación académica con modelos minúsculos: sirve como banco de pruebas para estudiar instruction following y pérdida de capacidades al reducir drásticamente el número de parámetros, dado su tamaño de 8,9 millones.
- Prototipado de arquitecturas personalizadas: al incluir modeling_atom.py con una implementación propia, permite experimentar con RoPE, RMSNorm y SwiGLU en un entorno controlado y de bajo coste computacional.
- Generación de fragmentos de TypeScript de ejemplo: es el único escenario con resultados prometedores según el autor, útil para borradores que luego se revisan manualmente.
- Investigación sobre tokenizadores propios: su vocabulario de 16.000 tokens y tokenizador propio permiten estudiar el impacto del tokenizador en tareas de código.
- Docencia y demostraciones: su reducido tamaño permite ejecutarlo en CPU o en GPU de gama baja para ilustrar el funcionamiento interno de un Transformer decoder-only.
- Pruebas de pipelines de evaluación de código: puede integrarse como baseline débil en arneses de evaluación de generación de código para contrastar con modelos mayores.
- Evaluación de robustez ante instrucciones: útil para estudiar cómo falla un modelo pequeño ante instrucciones ambiguas (confusión de lenguajes, repeticiones, respuestas truncadas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta evaluación cualitativa inicial sin métricas numéricas (MMLU, HumanEval, GSM8K u otras no aparecen). No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 8,9 millones de parámetros en fp32 los pesos ocupan aproximadamente 36 MB; en fp16 unos 18 MB. El cuello de botella no es la memoria sino la implementación (el script de ejemplo usa decodificación token a token en Python puro).
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; una RTX 4090, A100 o H100 funcionan sin problema, pero también una GPU integrada o incluso CPU.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 2060 o superiores, y en CPU.
- Opciones de despliegue: el autor proporciona un script PyTorch con safetensors, huggingface_hub y tokenizers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al usar una arquitectura y un tokenizador propios, la integración con esos motores requeriría portar modeling_atom.py.
- Latencia y throughput: no disponibles de forma medida. La decodificación de ejemplo es autoregresiva token a token sin caché KV explícita en el script, lo que limita el throughput en la práctica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Supernova-Atom-Developer-SFT-1 | 8,9 M | 512 | Apache-2.0 declarada, pesos bajo revisión | Hugging Face (Supernovallc) | Experimental, evaluación cualitativa escasa |
| SmolLM-135M (HuggingFaceTB) | 135 M | 2.048 | Apache-2.0 | Hugging Face | Mayor tamaño y contexto, con benchmarks publicados |
| Qwen2.5-Coder-0.5B | 0,5 B | 32.768 | Apache-2.0 | Hugging Face | Orientado a código, con benchmarks y soporte de tool calling |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache-2.0 | Hugging Face | Modelo pequeño con benchmarks públicos |

La comparación es orientativa: los modelos alternativos son entre 15 y 100 veces mayores y disponen de contextos y evaluaciones públicas mucho más amplios. No se dispone de benchmarks del modelo Supernova que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Puede generar código incorrecto o incompleto; el propio autor recomienda revisar y probar todo el código generado.
- Puede confundir lenguajes de programación entre sí.
- Puede repetir código o producir respuestas sin terminar.
- Puede malinterpretar instrucciones.
- Ventana de contexto muy limitada (512 tokens), insuficiente para archivos de código medianos o conversaciones largas.
- Solo declara inglés como idioma soportado; no hay capacidades multilingües documentadas.
- El estado de licencia de los pesos está bajo revisión según la model card; no debe asumirse Apache-2.0 para los pesos entrenados, lo que afecta a su uso comercial.
- Es un lanzamiento de investigación experimental, no un asistente de programación de propósito general fiable.
- No se documentan sesgos concretos, pero al ser un modelo entrenado con datos no divulgados, no puede descartarse la presencia de sesgos en el corpus.
- Riesgo de alucinación alto en un modelo de este tamaño, especialmente en código y afirmaciones factuales.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines automatizados.
- La arquitectura y el tokenizador propios dificultan el despliegue con motores estándar (vLLM, llama.cpp, Ollama, TGI) sin trabajo de portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Supernovallc/Supernova-Atom-Developer-SFT-1
- Modelo base: https://huggingface.co/Supernovallc/Supernova-Atom-Developer
- Organización en Hugging Face: https://huggingface.co/Supernovallc
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
