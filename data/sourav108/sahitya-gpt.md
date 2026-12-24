# Sourav108/sahitya-gpt

## Resumen

SahityaGPT es un modelo de generacion de texto de tipo GPT entrenado desde cero por el autor Sourav108, con aproximadamente 49 millones de parametros y orientado a la generacion de poesia en ingles. Se entreno primero con unos 100 millones de tokens de ingles procedente de FineWeb-Edu y despues se ajusto con poesia en dominio publico etiquetada con poeta y palabras clave. El repositorio publica una exportacion a ONNX en int8 (unos 50 MB) con cache de clave/valor, pensada para ejecutarse en el navegador mediante onnxruntime-web.

Su relevancia es practica mas que de rendimiento: demuestra un flujo completo de entrenamiento, ajuste y despliegue en cliente de un modelo pequeno de generacion de texto, con un tokenizador BPE de 16.384 tokens y un formato de prompt especifico para controlar autor y palabras clave. No compite con modelos grandes de proposito general, sino que sirve como ejemplo reproducible de un modelo de nicho ejecutable sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only) entrenado desde cero |
| Parametros totales | 49 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el formato de cache permite P + T posiciones) |
| Tipos de cuantizacion | int8 (exportacion ONNX); referencia en float32 |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) con cache de clave/valor |

## Arquitectura y entrenamiento

El modelo es un GPT decoder-only de 49 millones de parametros con tokenizador byte-level BPE de 16.384 tokens. El entrenamiento se divide en dos fases: una preetrenamiento de aproximadamente 100 millones de tokens de ingles sobre FineWeb-Edu (ODC-By 1.0), seguida de un ajuste fino sobre poesia en dominio publico procedente de Project Gutenberg y fuentes similares, etiquetada con poeta y palabras clave. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

La exportacion a ONNX incorpora cache de clave/valor: las entradas son `input_ids` (int64, 1 x T) y `past` (float32, n_layer x 2 x 1 x n_head x P x head_dim), y las salidas son `logits` de la ultima posicion (1 x vocab) y `present` con la cache extendida a P + T posiciones. La inferencia arranca con `past` vacio (P = 0) y el prompt completo, y despues se alimenta un token cada vez. Segun el autor, el modelo int8 se mantiene cerca del float32, con una divergencia KL media de 0,006 sobre los pasos con cache.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a poesia.
- Control de estilo mediante etiquetas de autor en el prompt (por ejemplo `<|author:tennyson|>`).
- Control de tema mediante bloque de palabras clave (`<|kw|>...<|/kw|>`), opcional.
- Etiqueta de idioma opcional (`<|lang:en|>`) y parada de generacion en `<|end|>`.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de poemas en el navegador sin backend: la exportacion ONNX int8 de unos 50 MB se ejecuta con onnxruntime-web usando la cache de clave/valor, lo que permite una demo interactiva completamente en cliente.
- Prototipado de interfaces de prompt con etiquetas de autor y palabras clave: el formato `<|author:...|><|kw|>...<|/kw|>` permite experimentar con control condicional de estilo y tema en un modelo pequeno.
- Educacion y talleres de IA: sirve para ilustrar el ciclo completo de preentrenamiento, ajuste fino y exportacion a ONNX con un coste de computo bajo (100 millones de tokens de preentrenamiento).
- Generacion de texto creativo marcado como IA: util en aplicaciones donde se requiere contenido poetico etiquetado explicitamente como generado por IA.
- Pruebas de cuantizacion int8: el autor reporta una divergencia KL media de 0,006 frente a float32, por lo que el modelo puede usarse como caso de estudio de perdida de calidad por cuantizacion.
- Integracion en aplicaciones web ligeras de bajo consumo: al no requerir GPU ni servidor, encaja en demos estaticas o extensiones de navegador con requisitos minimos de infraestructura.
- Evaluacion de sesgos y repeticion en modelos pequenos: su tendencia documentada a divagar y repetir lo convierte en un banco de pruebas para tecnicas de decodificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo reportado es la fidelidad de la cuantizacion: divergencia KL media de 0,006 entre el modelo int8 y el float32 sobre los pasos con cache. El autor indica ademas que las palabras clave aparecen en aproximadamente el 17 % de los poemas generados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 49 M de parametros en int8 el peso ronda los 50 MB, por lo que la huella es muy reducida.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecutarse en CPU dentro del navegador mediante onnxruntime-web.
- Cabe en cualquier GPU consumer y en CPU sin aceleracion dedicada.
- Opciones de despliegue: onnxruntime-web (navegador), ONNX Runtime en general; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SahityaGPT | 49 M | no disponible | Poesia en ingles, ONNX en navegador | MIT | Hugging Face (ONNX) |
| GPT-2 small | 124 M | 1024 tokens | Texto general en ingles | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 tokens | Texto general en ingles | MIT | Hugging Face |
| TinyStories (modelos pequenos) | 1 M - 33 M | no disponible | Narracion infantil en ingles | variable | Hugging Face |

La comparativa se basa en tamano y categoria; no hay datos de benchmarks publicados para SahityaGPT que permitan una comparacion de rendimiento.

## Limitaciones y advertencias

- Modelo pequeno entrenado con un corpus pequeno: los poemas divagan, se repiten y a menudo ignoran las palabras clave (aparecen en torno al 17 % de los poemas).
- El estilo del poeta elegido solo es reconocible en algunos casos (Tennyson, Frost, Wordsworth).
- Todo poema generado es contenido sintetico: el autor exige etiquetarlo como generado por IA y advierte de que no es obra de ningun poeta real.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado; al ser un modelo de generacion creativa, no debe usarse como fuente factual.
- Limitacion de idioma: solo ingles.
- Licencia MIT, permisiva para uso comercial, con las obligaciones habituales de atribucion.
- En produccion, la ausencia de benchmarks y de evaluaciones de seguridad supone un caveat importante; el modelo no esta pensado para tareas de razonamiento, codigo ni atencion al cliente.

## Enlaces

- Hugging Face: https://huggingface.co/Sourav108/sahitya-gpt
- Repositorio de codigo, entrenamiento y script de exportacion (`deploy/export_onnx.py`): https://github.com/Sourav108/sahitya-gpt
