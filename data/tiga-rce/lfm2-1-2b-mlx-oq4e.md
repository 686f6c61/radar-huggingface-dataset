# TiGa-RCE/LFM2-1.2B-MLX-oQ4e

## Resumen

LFM2-1.2B-MLX-oQ4e es una cuantizacion mixta del modelo LFM2-1.2B de Liquid AI, empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El checkpoint ha sido generado por el usuario TiGa-RCE mediante la herramienta oQ (oMLX v0.8.6rc1), que aplica cuantizacion de precision mixta por capas en lugar de una cuantizacion uniforme. El resultado es un peso medio efectivo de 4,801 bits por parametro sobre los 1.170 millones de parametros del modelo base, con un almacenamiento total de 0,654 GiB.

El modelo base LFM2 pertenece a la familia de modelos compactos de Liquid AI, disenados para inferencia eficiente en dispositivos con recursos limitados. Esta version cuantizada reduce el peso del checkpoint original a aproximadamente 0,7 GB, lo que permite ejecutarlo en equipos con memoria unificada modesta, como portatiles Mac con chip M1 o superior. La ficha del repositorio no incluye informacion sobre el pipeline, los idiomas soportados ni la licencia del modelo base, por lo que esos datos se marcan como no disponibles.

La relevancia de esta publicacion es practica: demuestra el flujo de cuantizacion mixta con oQ sobre modelos de la familia LFM2 y ofrece un artefacto listo para usar con la libreria MLX. No obstante, al tratarse de un repositorio con cero descargas y creado recientemente, no existen validaciones externas de calidad ni benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2 de Liquid AI; la model card no detalla la arquitectura) |
| Parametros totales | 1.170.340.608 (1,170B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64 (74,902% de los pesos), affine 5-bit grupo 64 (20,249%), affine 6-bit grupo 64 (4,838%), BF16 (0,011%); media efectiva 4,801 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base LFM2-1.2B ni los datos de entrenamiento utilizados por Liquid AI. Lo unico documentado es el proceso de cuantizacion: oQ (oMLX v0.8.6rc1) asigna precision variable a distintos tensores segun su sensibilidad, de modo que la mayor parte de los pesos (74,902%) se almacena en affine 4-bit con grupo de 64, un 20,249% en 5-bit y un 4,838% en 6-bit, mientras que una fraccion residual minima (0,011%) permanece en BF16. Esta distribucion busca preservar la calidad en las capas mas sensibles sin disparar el tamano del checkpoint.

El checkpoint resultante ocupa 0,702 GB (0,654 GiB) y contiene exclusivamente el modelo de lenguaje; no se documentan componentes adicionales como vision o audio. El autor indica que la version actual fue re-cuantizada el 2026-12-09 y recomienda volver a descargarla si se dispone de una copia anterior, lo que sugiere que hubo al menos una revision previa del artefacto.

## Capacidades

- Generacion de texto autoregresiva: al ser una cuantizacion del modelo de lenguaje LFM2-1.2B, hereda las capacidades del modelo base, aunque la model card no las detalla.
- Razonamiento y codigo: no disponible en la informacion proporcionada; depende del modelo base, cuyas capacidades no se documentan en este repositorio.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Inferencia en Apple Silicon: capacidad operativa confirmada por el formato MLX y la libreria declarada.

## Casos de uso

- Prototipado local en Mac: el checkpoint de 0,7 GB se carga con la libreria MLX en un portatil con memoria unificada de 8 GB o mas, lo que permite experimentar con generacion de texto sin GPU dedicada ni servicios en la nube.
- Evaluacion de cuantizacion mixta: investigadores que comparan oQ frente a cuantizaciones uniformes de 4 bits pueden usar este artefacto como referencia reproducible sobre el modelo LFM2-1.2B.
- Aplicaciones de escritorio offline: integracion en herramientas macOS que requieran un modelo de lenguaje embebido con baja huella de disco y sin conexion a internet.
- Filtrado y clasificacion de texto en el dispositivo: tareas de etiquetado o resumen sobre lotes pequenos que se beneficien de no enviar datos a servidores externos.
- Pruebas de integracion con MLX: desarrolladores que validan pipelines de inferencia en MLX (tokenizacion, generacion, muestreo) pueden emplear este checkpoint como caso de prueba ligero.
- Docencia y experimentacion: entorno de bajo coste para demostrar tecnicas de cuantizacion y despliegue de modelos en hardware de consumo.
- Generacion asistida en editores locales: siempre que el modelo base rinda adecuadamente en tareas de completado, el tamano reducido permite mantenerlo residente en memoria junto a otras aplicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la distribucion de bits y el tamano del checkpoint, sin metricas de calidad (perplejidad, MMLU, HumanEval ni similares) ni comparaciones con el modelo sin cuantizar.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 0,654 GiB en disco; en inferencia hay que sumar la cache KV y el overhead del runtime MLX, por lo que se recomienda un minimo de 2-4 GB de memoria disponible.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores) con memoria unificada; la libreria MLX no esta pensada para GPU NVIDIA.
- GPU consumer: cabe holgadamente en cualquier Mac con 8 GB de memoria unificada o mas; no aplica a tarjetas graficas discreteas por el formato MLX.
- Opciones de despliegue: MLX (libreria declarada) y el ecosistema oMLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos estan en formato MLX y no en GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2-1.2B-MLX-oQ4e (este) | 1,170B | no disponible | MLX safetensors, cuantizacion mixta 4,801 bits/peso | no disponible | Requiere Apple Silicon; checkpoint de 0,654 GiB |
| LFM2-1.2B (modelo base de Liquid AI) | 1,2B | no disponible | safetensors | no disponible en esta ficha | Referencia sin cuantizar; pesos completos en BF16/F16 |
| Cuantizaciones GGUF de modelos ~1B (p. ej. Llama 3.2 1B Q4_K_M) | ~1,2B | 128K en Llama 3.2 | GGUF | Llama 3.2 Community License | Compatible con llama.cpp y Ollama; multiplataforma |

La comparacion con alternativas concretas queda limitada porque la informacion proporcionada no incluye datos del modelo base ni de otros checkpoints de la familia LFM2. No se dispone de cifras de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no es posible confirmar si se permite uso comercial; hay que consultar la licencia del modelo base LFM2-1.2B antes de desplegarlo en produccion.
- Idiomas no declarados: se desconoce la cobertura linguistica real del modelo base y, por extension, de esta cuantizacion.
- Sin benchmarks: no hay evidencia publicada de la perdida de calidad introducida por la cuantizacion mixta frente al modelo original.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se documentan mitigaciones.
- Sesgos: no disponibles; la model card no incluye evaluaciones de sesgo ni de seguridad.
- Repositorio sin validacion externa: cero descargas y cero likes en el momento de la consulta; el artefacto no ha sido verificado por terceros.
- Dependencia de plataforma: el formato MLX limita su uso a hardware Apple Silicon; no es portable a CUDA ni a CPU generica sin conversion.
- Revision del artefacto: el autor advierte de que la version actual reemplaza a una anterior; conviene verificar el hash del checkpoint descargado.
- Contexto desconocido: al no documentarse la longitud de contexto, no se puede garantizar el comportamiento en conversaciones o documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TiGa-RCE/LFM2-1.2B-MLX-oQ4e
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Modelo base LFM2 de Liquid AI: no disponible en la informacion proporcionada (no se enlaza un repositorio concreto)
- Paper, blog o demo del modelo base: no disponible en la informacion proporcionada
