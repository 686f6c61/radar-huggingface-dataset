# zubairH123/tinydocs-lm-600k

## Resumen

TinyDocs-LM-600K es un modelo de lenguaje a nivel de caracter de 604.487 parametros, entrenado desde cero con NumPy sobre CPU por Zubair Hussain. Su proposito no es competir con modelos de lenguaje convencionales, sino servir como experimento educativo y de escalado de datos: el repositorio contiene seis versiones del mismo diseno que solo difieren en la cantidad de texto de entrenamiento (de 10.000 a 1.213.005 caracteres), lo que permite observar el efecto del tamano del dataset sobre el error en paginas no vistas.

La arquitectura es una MLP de dos capas (char-MLP) que lee los 24 caracteres anteriores y predice el siguiente, con un vocabulario de 95 caracteres ASCII imprimibles. El modelo imita el estilo de la documentacion de Next.js, pero no conoce hechos, no sigue instrucciones ni responde preguntas. Su relevancia actual es metodologica: demuestra que es posible entrenar y desplegar un modelo de lenguaje funcional con herramientas minimas (NumPy, CPU de portatil) y publicar curvas de aprendizaje reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Char-MLP (MLP de dos capas, ventana de 24 caracteres) |
| Parametros totales | 604.487 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24 caracteres |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red neuronal de dos capas completamente conectadas que opera a nivel de caracter: `embedding.weight` (95 × 24, 2.280 parametros), `hidden.weight` (576 × 896, 516.096 parametros) con su bias (896), y `output.weight` (896 × 95, 85.120 parametros) con su bias (95). La entrada son los 24 caracteres previos y la salida es una distribucion sobre los 95 caracteres ASCII imprimibles.

El entrenamiento se realizo con el optimizador Adam (beta 0.9 y 0.999), learning rate de 0.0015 con decaimiento coseno hasta 0.00015, batch size de 256, perdida de entropia cruzada sobre el siguiente caracter y precision float32. El limite fue de 9.000 pasos con early stopping sobre paginas de validacion, semilla 7, y se ejecuto en una CPU de portatil (Intel Core i7-7700HQ) sin GPU. Los datos provienen del dataset `zubairH123/tinydocs-nextjs-clean-text` (documentacion de Next.js 16.4.5, licencia MIT). No se emplearon tecnicas de RLHF ni DPO.

## Capacidades

- Generacion de texto a nivel de caracter imitando el estilo de la documentacion de Next.js.
- Generacion autoregresiva con ventana fija de 24 caracteres.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada a ingles y caracteres ASCII imprimibles.
- No dispone de modo de razonamiento, vision ni audio.
- Ejecucion en CPU con NumPy como unica dependencia de inferencia.

## Casos de uso

- Demostracion educativa de entrenamiento de modelos: el modelo permite mostrar de principio a fin como se construye, entrena y evalua un modelo de lenguaje, con codigo y pesos incluidos.
- Estudio de escalado de datos: las seis versiones permiten trazar una curva de aprendizaje real comparando 10.000, 30.000, 100.000, 300.000, 1.000.000 y 1.213.005 caracteres de entrenamiento.
- Analisis de memorizacion frente a generalizacion: las versiones pequenas (10.000 y 100.000 caracteres) memorizan mas, y el modelo sirve para ilustrar la diferencia entre error en entrenamiento y en paginas no vistas.
- Prototipado de pipelines de inferencia minimos: util como ejemplo de carga de pesos safetensors y generacion autoregresiva con NumPy puro, sin frameworks pesados.
- Docencia en cursos de machine learning: permite explicar embedding, MLP, entropia cruzada y decodificacion con temperatura sobre un modelo inspeccionable en su totalidad.
- Demo interactiva en navegador: la model card enlaza un Space de Hugging Face para probar la generacion de texto sin instalar nada.

## Benchmarks y rendimiento

Resultados declarados por el autor (bits per character sobre 34 paginas no vistas del dataset `TinyDocs Next.js Clean Text`, split test; menor es mejor):

| Caracteres de entrenamiento | Palabras reales escritas | Score en texto de entrenamiento | Score en paginas no vistas | Mejor paso | Archivo |
|---:|---:|---:|---:|---:|---|
| 10.000 | 14% | 2,42 | 4,27 | 250 | `checkpoints/model-10kb.safetensors` |
| 30.000 | 14% | 3,16 | 3,68 | 250 | `checkpoints/model-30kb.safetensors` |
| 100.000 | 57% | 1,48 | 3,13 | 5.750 | `checkpoints/model-100kb.safetensors` |
| 300.000 | 59% | 2,05 | 2,56 | 9.000 | `checkpoints/model-300kb.safetensors` |
| 1.000.000 | 52% | 2,40 | 2,53 | 9.000 | `checkpoints/model-1000kb.safetensors` |
| 1.213.005 | 51% | 2,42 | 2,50 | 9.000 | `model.safetensors` |

El resultado del model-index oficial corresponde a la version principal (1.213.005 caracteres): 2,504 bits per character en el split test. El autor senala que las ejecuciones son unicas, con una sola semilla, y que las versiones mayores seguian mejorando al alcanzar el limite de 9.000 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB (604.487 parametros en float32, aproximadamente 2,4 MB de pesos).
- GPU recomendadas: no requiere GPU; se ejecuta en CPU.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, incluida una CPU de portatil.
- Opciones de despliegue: NumPy como unica dependencia; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma oficial; el entrenamiento completo se ejecuto en un Intel Core i7-7700HQ sin GPU.
- Espacio en disco del repositorio: practicamente 0 GB segun los metadatos del Hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyDocs-LM-600K | 604.487 | 24 caracteres | Char-MLP, NumPy, CPU | MIT | Hugging Face |
| GPT-2 small | 124 millones | 1.024 tokens | Transformer, BPE | MIT | Hugging Face |
| TinyStories (modelos pequenos) | decenas de millones | cientos de tokens | Transformer, subword | MIT (segun variante) | Hugging Face |

No se dispone de comparativas oficiales con modelos de la misma categoria en la informacion proporcionada. La diferencia clave frente a alternativas como GPT-2 small o los modelos de TinyStories es el orden de magnitud en parametros (tres ordenes menor), el nivel de caracter y la ausencia de instrucciones o conocimiento factual.

## Limitaciones y advertencias

- Solo ingles y solo caracteres ASCII imprimibles.
- Un unico dominio: ha visto exclusivamente documentacion de Next.js.
- Inventa palabras y ajustes de configuracion que no existen; su salida no debe usarse como documentacion.
- No sigue instrucciones, no responde preguntas y no conoce hechos.
- Los scores comparan las versiones del propio modelo entre si y no predicen el comportamiento de modelos preentrenados grandes al hacer fine-tuning.
- Las ejecuciones usan una sola semilla y el limite de 9.000 pasos; los resultados pueden variar ligeramente al repetir el entrenamiento.
- Licencia MIT para pesos y codigo; el texto de entrenamiento procede de la documentacion de Next.js 16.4.5 (copyright Vercel, Inc., MIT). El proyecto no esta afiliado a Vercel.
- No apto para uso en produccion como asistente, chatbot ni generador de documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zubairH123/tinydocs-lm-600k
- Dataset: https://huggingface.co/datasets/zubairH123/tinydocs-nextjs-clean-text
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/zubairH123/tinydocs-lm-demo
- Articulo del autor: https://zubairhussain.xyz/blogs/how-much-data-to-train-your-own-ai-model
- Sitio del autor: https://zubairhussain.xyz
