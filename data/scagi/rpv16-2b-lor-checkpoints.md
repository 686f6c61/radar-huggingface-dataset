# ScAGI/RPV16-2B-Lor-checkpoints

## Resumen
RPV16-2B-Lor-checkpoints es un checkpoint de investigación de 1.990.168.066 parámetros (aproximadamente 2B) publicado por ScAGI en el formato nativo AGILLM v6. Se trata de un checkpoint de preentrenamiento que incluye pesos, estado del optimizador y topología dispersa, entrenado sobre FineWeb-Edu hasta el paso 683.994, con 33.620.189.184 tokens vistos. El modelo se entrenó en una única GPU NVIDIA B300 con Python 3.11 y cuantización personalizada en CUDA.

Su relevancia es limitada como modelo listo para producción: la propia model card indica que dos pruebas cortas de generación produjeron texto repetitivo y que el checkpoint no tiene capacidad demostrada de chat ni de código. El interés es principalmente de investigación en el pipeline de preentrenamiento, el formato de checkpoint y la recuperación exacta del estado del entrenamiento. El tamaño total del repositorio es de 1408.2 GB, lo que incluye checkpoints y artefactos auxiliares, no solo el archivo de pesos público de 12.175.794.166 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (formato nativo AGILLM v6; la model card no detalla si es transformer, MoE u otra) |
| Parametros totales | 1.990.168.066 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el entrenamiento usa cuantizacion CUDA personalizada y decodifica pesos cuantizados a BF16 para la multiplicación matricial; se menciona un test nativo NVFP4 separado) |
| Idiomas soportados | No disponible (entrenado sobre FineWeb-Edu) |
| Licencia | No disponible |
| Formato de pesos | Formato nativo AGILLM v6 (.pt); el checkpoint público mide 12.175.794.166 bytes |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna del modelo más allá del formato nativo AGILLM v6 y de la presencia de topología dispersa. El checkpoint contiene 3.084 tensores reconstruidos bit a bit en la verificación del autor, junto con el estado del optimizador y datos de recuperación. El entrenamiento se ejecutó en una sola NVIDIA B300 con CUDA 12.8 y Triton con ptxas 12.9.86, compilando un cuantizador CUDA propio (`fused_quant.cu`) con PTX compatible hacia adelante.

El dataset utilizado fue FineWeb-Edu en una revisión fija. El paso 683.405, con 33.591.238.656 tokens vistos, marca el checkpoint inicial antes del cambio a FineWeb-Edu; el paso 683.994, con 33.620.189.184 tokens, es el último con pesos verificados. El paso 684.450 (33.642.602.496 tokens) fue el último registrado en la VM caducada, pero no se recuperaron pesos. La ruta de entrenamiento decodificaba pesos cuantizados a BF16 para la multiplicación matricial; un test nativo NVFP4 separado no afectó a esta ejecución. No se mencionan RLHF, DPO ni ajuste por instrucciones.

## Capacidades
- Generación de texto básica: la model card reporta dos pruebas cortas de generación que produjeron texto repetitivo.
- Sin capacidad demostrada de chat ni de código.
- Preentrenamiento puro: no hay evidencia de tool calling, function calling, razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingües: no disponibles; el entrenamiento se realizó sobre FineWeb-Edu.
- Continuación de entrenamiento: el checkpoint incluye estado del optimizador y topología dispersa, lo que permite reanudar el preentrenamiento.
- Verificación de integridad: se proporcionan sumas SHA-256 para comprobar la descarga.

## Casos de uso
- Investigación de formatos de checkpoint: el repositorio sirve para estudiar el formato nativo AGILLM v6, la reconstrucción bit a bit de tensores y la serialización de estado del optimizador. Es adecuado porque incluye código de entrenamiento, tokenizador y recibo de checkpoint.
- Reanudación de preentrenamiento en investigación: con la topología dispersa y el estado del optimizador, un equipo puede continuar el entrenamiento desde el paso 683.994, siempre que cuente con los datos privados de recuperación o acepte iniciar un nuevo flujo de datos.
- Reproducibilidad de experimentos de cuantización: el código CUDA del cuantizador y los ajustes de ejecución permiten reproducir la ruta de cuantización decodificada a BF16 en una B300.
- Auditoría de integridad de artefactos grandes: las sumas SHA-256 y la verificación de descarga anónima completa son un caso práctico para pipelines de validación de modelos.
- Estudio de curvas de entrenamiento sobre FineWeb-Edu: los pasos 683.405 y 683.994 permiten comparar el efecto del cambio de dataset en un run documentado.
- Base para experimentos de generación especulativa o evaluación temprana: aunque la calidad es baja, el checkpoint puede servir para medir métricas de repetitividad y perplejidad en etapas tempranas del preentrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; con 1.990.168.066 parámetros, en BF16 serían aproximadamente 4 GB de pesos, en FP16 unos 4 GB y en cuantización de 8 bits unos 2 GB, sin contar overhead de activaciones ni contexto.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una NVIDIA B300.
- GPU de consumo: no confirmado; por tamaño de parámetros podría caber en GPUs de consumo de 8 GB o más en cuantizaciones bajas, pero no hay soporte documentado de formatos GGUF ni de motores de inferencia estándar.
- Opciones de despliegue: no disponibles; el formato nativo AGILLM v6 requiere el código de entrenamiento incluido en `training/b300`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RPV16-2B-Lor-checkpoints | 1.990.168.066 | No disponible | Sin benchmarks; generación repetitiva según el autor | No disponible | Checkpoint público en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para establecer una comparativa con modelos de la misma categoría.

## Limitaciones y advertencias
- Calidad de generación muy limitada: el autor indica que dos pruebas cortas produjeron texto repetitivo y que no hay capacidad demostrada de chat ni de código.
- Checkpoint de preentrenamiento, no ajustado por instrucciones: no debe usarse como asistente conversacional en producción.
- Continuación exacta dependiente de datos privados: el archivo público omite la posición del dataset y las muestras en cola; una continuación solo con datos públicos inicia un nuevo flujo de datos.
- Licencia no especificada: no hay información sobre restricciones de uso comercial; debe contactarse con el autor antes de cualquier uso productivo.
- Idiomas no especificados: no hay garantía de rendimiento multilingüe.
- Tamaño del repositorio muy elevado (1408.2 GB): requiere espacio de almacenamiento considerable y descarga mediante Git LFS.
- Formato propietario AGILLM v6: sin soporte documentado en motores de inferencia estándar, lo que dificulta el despliegue.
- Sesgos y alucinaciones: no evaluados en la información disponible; el entrenamiento sobre FineWeb-Edu puede heredar sesgos del corpus web filtrado.
- Paso 684.450 sin pesos recuperados: no existe checkpoint verificado para el último paso registrado.

## Enlaces
- Hugging Face: https://huggingface.co/ScAGI/RPV16-2B-Lor-checkpoints
- Checkpoint inicial (paso 683.405): https://huggingface.co/MarxistLeninist/AGILLM-GB10-1PF/tree/c72234500c4834eb3d476ccb1be4ff636c8aa03f/recovery/tied
- Dataset FineWeb-Edu (revisión fijada): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9
