# phongka79d/klein-vi-dit-lora-v1

## Resumen

klein-Vi es un adaptador LoRA de tipo text-to-image entrenado sobre el modelo base black-forest-labs/FLUX.2-klein-base-4B. Lo desarrolla el usuario phongka79d y su propósito es aprender un estilo de dibujo ("phần vẽ") a partir de 400 imágenes generadas por Qwen-Image-2.1 en su variante de ChatR Labs. El adaptador se publica como un checkpoint experimental de la decisión D-040 del proyecto, y su uso queda condicionado a los resultados de medición recogidos en la documentación del repositorio.

El LoRA tiene un tamaño de repositorio de 0,3 GB y se distribuye en formato safetensors con pesos de adaptador (rank 32, alpha 32). Se entrenó con el script `train_dreambooth_lora_flux2_klein.py` de diffusers v0.39.0 durante 1.000 pasos, con resolución de 512×512 y batch de 4. La integración prevista es fusionarlo sobre la variante de un solo paso `epfl-vita/flux2-klein-1step-rdm` mediante el script `infer/dit_lora.py` del repositorio jeveration.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de adaptación de estilo sobre FLUX.2-klein; por otro, ilustra una cadena de licencias problemática, ya que los datos de entrenamiento provienen de un modelo Qwen y el adaptador hereda la Qwen Research License, lo que restringe su uso a investigación y evaluación no comercial. No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre DiT del modelo base FLUX.2-klein-base-4B |
| Parametros totales | no disponible (adaptador LoRA; rank 32, alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | qwen-research-license (uso solo para investigación y evaluación, no comercial) |
| Formato de pesos | safetensors (`checkpoint-<paso>/pytorch_lora_weights.safetensors`) |
| Modelo base | black-forest-labs/FLUX.2-klein-base-4B |
| Tamano del repositorio | 0,3 GB |
| Resolucion de entrenamiento | 512×512 |
| Rango / alpha | 32 / 32 |
| Pasos de entrenamiento | 1.000 (checkpoints cada 250 pasos) |
| Dataset | klein-vi-teacher-qwen21-v1 (400 imagenes) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango (rank 32, alpha 32) aplicado sobre el transformer de difusión (DiT) de FLUX.2-klein-base-4B. No modifica la arquitectura del modelo base: inyecta matrices de bajo rango en las capas del DiT para ajustar el comportamiento generativo hacia el estilo aprendido. El entrenamiento se realizó con el script `train_dreambooth_lora_flux2_klein.py` incluido en diffusers v0.39.0, con resolución de 512×512, batch de 4 y tasa de aprendizaje de 1e-4 durante 1.000 pasos, guardando checkpoints cada 250 pasos.

Los datos de entrenamiento proceden del dataset `klein-vi-teacher-qwen21-v1`, compuesto por 400 imágenes "profesor" generadas por Qwen-Image-2.1 (variante de ChatR Labs) con captions sometidos a un proceso de decontaminación frente al conjunto de medida. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales. La innovación destacable es la destilación de estilo desde un modelo profesor (Qwen-Image-2.1) hacia un adaptador sobre un modelo base distinto (FLUX.2-klein), lo que explica la herencia de licencia descrita por el autor.

## Capacidades

- Generación de imágenes text-to-image con un estilo de dibujo específico aprendido del modelo profesor Qwen-Image-2.1.
- Ajuste fino de estilo sobre el modelo base FLUX.2-klein-base-4B mediante fusión del adaptador LoRA.
- Compatible con la variante de un solo paso `epfl-vita/flux2-klein-1step-rdm` para inferencia rápida.
- Checkpoints intermedios disponibles cada 250 pasos para comparar calidad y sobreajuste.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking.
- Capacidades multilingües: no disponibles; el autor no documenta idiomas de los prompts.
- No se documenta soporte de control de composición, inpainting ni otras tareas más allá de text-to-image.

## Casos de uso

- Investigación sobre destilación de estilo: el adaptador permite estudiar cómo se transfiere un estilo visual desde un modelo profesor (Qwen-Image-2.1) a un modelo base distinto (FLUX.2-klein) mediante LoRA de bajo rango, comparando checkpoints intermedios.
- Evaluación de metodologías de decontaminación de captions: el dataset incluye captions decontaminados frente a un conjunto de medida, lo que permite reproducir y auditar el efecto de esa práctica en la calidad de la generación.
- Experimentación académica con LoRA sobre DiT: sirve como ejemplo reproducible de entrenamiento con diffusers v0.39.0 (rank 32, 1.000 pasos, 512×512) para quienes investigan adaptadores de bajo rango en modelos de difusión.
- Pruebas de inferencia en un solo paso: al fusionarse sobre `epfl-vita/flux2-klein-1step-rdm`, permite medir la viabilidad de generar imágenes con estilos personalizados en un único paso de difusión.
- Estudio de cadenas de licencias en IA generativa: caso práctico para analizar cómo un adaptador hereda la licencia restrictiva de los datos de entrenamiento (Qwen Research License) aunque el modelo base tenga otra licencia.
- Comparación de checkpoints para control de sobreajuste: los checkpoints cada 250 pasos permiten evaluar la evolución del estilo y detectar degradación o memorización del dataset de 400 imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base FLUX.2-klein-base-4B (4B parámetros) y del modo de precisión empleado.
- GPU recomendadas: no disponible; el autor no especifica hardware de entrenamiento ni de inferencia.
- Compatibilidad con GPU de consumo: no disponible; no se confirma que quepa en tarjetas consumer.
- Opciones de despliegue: el autor indica el uso del script `infer/dit_lora.py` del repositorio jeveration para fusionar el LoRA sobre `epfl-vita/flux2-klein-1step-rdm`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline de difusión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klein-Vi (este) | LoRA sobre FLUX.2-klein-base-4B | adaptador rank 32 | no aplica | qwen-research-license (no comercial) | Hugging Face, 0 descargas |
| FLUX.2-klein-base-4B | DiT text-to-image | 4B | no aplica | no disponible en la informacion | Hugging Face (modelo base) |
| epfl-vita/flux2-klein-1step-rdm | Variante de un paso de FLUX.2-klein | no disponible | no aplica | no disponible en la informacion | Hugging Face (destino de fusión) |
| Qwen-Image-2.1 (ChatR Labs) | Modelo profesor text-to-image | no disponible | no aplica | qwen-research-license | Hugging Face (origen de datos) |

## Limitaciones y advertencias

- Licencia restrictiva: la Qwen Research License limita el uso a investigación y evaluación no comercial; no se permite uso comercial del adaptador.
- Herencia de licencia por los datos: aunque el modelo base sea FLUX.2-klein, el adaptador se entrenó con imágenes de Qwen-Image-2.1 y por tanto arrastra la licencia de Qwen, lo que puede generar conflictos con los términos del modelo base.
- Carácter experimental: el autor lo describe como checkpoint de prueba de la decisión D-040 y su uso depende de los resultados de medición recogidos en `docs/decisions.md`; no es una versión estable.
- Dataset pequeño: solo 400 imágenes de entrenamiento, lo que aumenta el riesgo de sobreajuste al estilo del profesor y de escasa generalización.
- Sesgos: no documentados; al derivar de un modelo profesor concreto, puede reproducir los sesgos visuales y estilísticos de Qwen-Image-2.1.
- Riesgo de alucinación visual: no evaluado; no hay métricas de fidelidad prompt-imagen publicadas.
- Idiomas: no se especifican los idiomas soportados en los prompts.
- Sin tracción comunitaria: 0 descargas y 0 likes, sin validación externa ni reportes de calidad.
- Resolución de entrenamiento limitada a 512×512; el comportamiento a resoluciones mayores no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phongka79d/klein-vi-dit-lora-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Variante de un paso para fusión: https://huggingface.co/epfl-vita/flux2-klein-1step-rdm
- Licencia Qwen Research License: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/LICENSE
- Script de entrenamiento (diffusers v0.39.0): `train_dreambooth_lora_flux2_klein.py`
- Script de inferencia: `infer/dit_lora.py` (repositorio jeveration)
- Dataset de entrenamiento: `klein-vi-teacher-qwen21-v1`
- Repositorio de LoRA de texto relacionado: `klein-vi-lora`
