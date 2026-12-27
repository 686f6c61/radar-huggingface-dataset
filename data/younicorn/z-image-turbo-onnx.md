# Younicorn/z-image-turbo-ONNX

## Resumen

Younicorn/z-image-turbo-ONNX es un repositorio de grafos ONNX que redistribuye el modelo de difusion texto-a-imagen Z-Image-Turbo en dos precisiones (fp16 y q4f16 cuantizada a 4 bits), a partir del trabajo sharded de cretz/Z-Image-Turbo-ONNX-sharded. Lo publica el usuario Younicorn en Hugging Face con licencia Apache-2.0 y pipeline text-to-image, orientado a ejecucion en navegador via WebGPU y en dispositivos moviles con ONNX Runtime.

La relevancia practica del repositorio reside en que empaqueta todas las precisiones en un solo lugar con pesos externos (`*.onnx_data`) y grafos divididos por componente (`onnx/{component}_{precision}.onnx`), de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin conversiones adicionales. La variante q4f16 comprime el modelo a 6.338 MB con una fidelidad de 79.57 frente a la referencia float32, lo que habilita inferencia en GPU consumer y en entornos con memoria restringida.

Las etiquetas del modelo lo clasifican como arquitectura s3-dit (diffusion transformer), cuantizacion 4-bit q4f16, soporte WebGPU, browser y mobile. El repositorio ocupa 37,8 GB por albergar ambas precisiones junto con los pesos externos y variantes de decodificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | S3-DiT (diffusion transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | fp16 y q4f16 (pesos 4-bit, computo float16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Libreria | onnx |
| Tamano del repo | 37,8 GB |
| Modelo base | cretz/Z-Image-Turbo-ONNX-sharded |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer de la familia S3-DiT segun las etiquetas del repositorio. Se distribuye en dos variantes: `fp16`, con pesos y computo en float16, y `q4f16`, con pesos cuantizados a 4 bits y computo en float16. Los grafos se organizan por componente (`onnx/{component}_{precision}.onnx`), lo que permite cargar selectivamente el codificador de texto, el denoiser y el VAE segun el programa de ONNX Runtime que se utilice.

El autor indica que la variante `q4f16` no incluye los grafos `scheduler_step` ni `vae_pre_process`, que deben tomarse de la variante `fp16`. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no aparecen listadas. Los grafos originales en float32, que sirven de referencia para construir las demas precisiones, no están publicados. No hay informacion disponible sobre el corpus de entrenamiento, el numero de tokens de imagen, la composicion del dataset ni sobre el uso de tecnicas de ajuste por reinforcement learning o preferencias.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image).
- Inferencia en navegador mediante WebGPU, segun las etiquetas del repositorio.
- Ejecucion en dispositivos moviles con ONNX Runtime.
- Carga directa desde Python, C++, C# y transformers.js, al ser grafos ONNX estandar.
- Variante cuantizada q4f16 pensada para entornos con VRAM o memoria limitada.
- Distribucion sharded por componente, que permite cargar solo el subgrafo necesario.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso, por tratarse de un modelo de generacion de imagen.

## Casos de uso

- Generacion de imagenes en el navegador sin backend: los grafos ONNX pueden ejecutarse con ONNX Runtime Web via WebGPU, de modo que una aplicacion cliente puede producir imagenes a partir de prompts de texto sin enviar datos a un servidor.
- Aplicaciones web progresivas de generacion de imagenes: la variante q4f16, con 6.338 MB de pesos, cabe en un dispositivo de consumo y permite cachear el modelo en el navegador para inferencias repetidas.
- Generacion de imagenes en movil: los grafos q4f16 estan etiquetados para mobile y pueden integrarse en apps nativas que usen ONNX Runtime movil.
- Prototipado rapido en entornos .NET y C#: la disponibilidad de grafos ONNX estandar permite integrar la generacion de imagenes en aplicaciones de escritorio o servicios sin depender de frameworks de difusion especificos.
- Integracion en pipelines de transformers.js: los servidores o funciones edge que ya usan transformers.js pueden cargar los grafos y ofrecer generacion de imagen junto a otras tareas de la libreria.
- Experimentacion academica con cuantizacion de diffusion transformers: el repositorio publica la fidelidad medida de cada precision (79.57 en q4f16 frente a la referencia float32), lo que sirve como punto de comparacion reproducible en entornos consumer.
- Despliegue offline en kioscos o dispositivos industriales: la variante q4f16, con pesos de 6.338 MB y 8.275 MB de memoria medida en carga ligera, permite servir generacion de imagen en equipos sin GPU dedicada de servidor pero con GPU integrada compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) por tratarse de un modelo de generacion de imagen. El autor si publica metricas propias de calidad y rendimiento por precision, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 20.264 MB | GPU, CPU | 80.07 | 0.00053 img/s (CPU) | no medida |
| q4f16 | 6.338 MB | GPU | 79.57 | 0.24 img/s | 8.275 MB |

La metrica de calidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales, con 1 como identico. La metrica de velocidad usa prompts en ingles (agreement) y la memoria es la que consume el proceso en carga ligera; lotes mayores o los pools de memoria por defecto de ONNX Runtime incrementan el consumo.

## Requisitos de hardware

- VRAM estimada: la variante fp16 carga 20.264 MB de pesos; la variante q4f16 carga 6.338 MB y reporta 8.275 MB de memoria de proceso en carga ligera.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es el hardware donde se reportan las mediciones. No se publican recomendaciones adicionales.
- GPU consumer: la variante q4f16 cabe en GPU consumer de 8-12 GB. La fp16 de 20.264 MB requiere GPU con al menos 24 GB o el uso conjunto de memoria de sistema.
- CPU: la variante fp16 se ejecuta en CPU a 0.00053 imagenes/s (aproximadamente media hora por imagen) en un Intel i7-8700K. La q4f16 no esta pensada para CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con backend CUDA en GPU, WebGPU en navegador y runtime movil.
- Latencia y throughput: 0.24 imagenes/s en q4f16 sobre RTX 4070 Ti (aproximadamente 4,2 segundos por imagen); 0.00053 imagenes/s en fp16 sobre CPU.
- Caveat de carga: la variante q4f16 no incluye `scheduler_step` ni `vae_pre_process`; hay que cargar estos grafos desde la variante fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/z-image-turbo-ONNX | no disponible | no aplica | 0.24 img/s en q4f16 (RTX 4070 Ti) | Apache-2.0 | Hugging Face, 37,8 GB |
| cretz/Z-Image-Turbo-ONNX-sharded (modelo base) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |
| Z-Image-Turbo (original, no en la informacion proporcionada) | no disponible | no aplica | no disponible | no disponible | no disponible |

Solo se dispone de datos de los dos repositorios ONNX mencionados en la informacion proporcionada. No se han facilitado resultados comparativos frente a otros modelos de generacion de imagen.

## Limitaciones y advertencias

- El modelo no incluye informacion sobre el dataset de entrenamiento, por lo que no se puede evaluar la diversidad cultural ni los sesgos representados en las imagenes generadas.
- Es un modelo de difusion de generacion de imagen: no soporta razonamiento textual, codigo, matematicas ni tool calling. Aplicarlo fuera de su pipeline text-to-image produce resultados invalidos.
- Los idiomas soportados no estan documentados. La metrica de calidad se midio con prompts en ingles, por lo que el comportamiento con prompts en castellano no está verificado.
- La variante q4f16 no incluye `scheduler_step` ni `vae_pre_process`; es necesario cargarlos de la variante fp16, lo que complica el despliegue si solo se desea la version cuantizada.
- Los grafos float32 de referencia no se publican, por lo que la reproducibilidad de la metrica de fidelidad no es completa fuera del autor.
- El repositorio ocupa 37,8 GB, lo que exige espacio de disco significativo y no todos los clientes pueden descargarlo completo.
- La variante q4f16 tiene una fidelidad de 79.57 frente a float32, lo que implica diferencias visibles respecto al modelo original en algunas entradas.
- El repositorio se ha actualizado recientemente (27/12/2026) y cuenta con 102 descargas y 1 like, por lo que no hay aun evidencia comunitaria amplia de estabilidad o de problemas en produccion.
- No se documentan restricciones de uso comercial adicionales a las de la licencia Apache-2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/z-image-turbo-ONNX
- Modelo base: https://huggingface.co/cretz/Z-Image-Turbo-ONNX-sharded
