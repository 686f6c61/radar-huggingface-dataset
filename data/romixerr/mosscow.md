# RomixERR/MossCow

## Resumen

MossCow es un merge de pesos de modelos de generación de imágenes texto-a-imagen construido sobre OpenMOSS-Team/MOSS-Image-SFT, publicado por el usuario RomixERR en Hugging Face. Combina variantes SFT del modelo base mediante mezcla de pesos con una LoRA adicional, y está ajustado específicamente para la generación de personas fotorrealistas, piel con aspecto natural y escenas con iluminación compleja de clave baja (low-key).

El modelo se distribuye bajo licencia Apache 2.0 y ocupa 10,2 GB en el repositorio. Está etiquetado como NSFW y sin filtro de contenido integrado, dirigido a un público adulto y a flujos de trabajo en ComfyUI. Su relevancia radica en ser un ejemplo de modelo comunitario derivado por merge de pesos, con recomendaciones de muestreo propias (Euler, Beta57, 31 pasos, CFG 3.5) distintas de las del modelo base.

No se dispone de información sobre la arquitectura interna, el número de parámetros ni los datos de entrenamiento originales en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion texto-a-imagen, detalles no especificados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible; el autor indica uso en bf16 con VAE en fp32 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (tamano del repo: 10,2 GB) |

## Arquitectura y entrenamiento

MossCow es un merge de pesos: combina variantes SFT de OpenMOSS-Team/MOSS-Image-SFT mediante mezcla de pesos y añade una LoRA encima. El ajuste está orientado a personas fotorrealistas, piel viva natural e iluminación low-key compleja. No se han publicado detalles sobre la arquitectura del modelo base, el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO.

El autor documenta un comportamiento notable: el modelo es muy literal y sensible al prompt, sin interpretación ni suavizado semántico. Recomienda configuraciones de muestreo específicas (sampler Euler, scheduler Beta57, 31 pasos, CFG 3.5, sin layer skipping, dtype bf16 con VAE fp32), que difieren de los valores por defecto del modelo base (Euler, 50 pasos, CFG 3.0, con salto de la capa 22 en la rama negativa). Las dimensiones de imagen deben ser múltiplos positivos de 16.

## Capacidades

- Generación de imágenes texto-a-imagen con foco en personas fotorrealistas y piel natural.
- Iluminación compleja de clave baja (side light, rim light, low warm key, doble fuente).
- Soporte de prompt negativo, con rama negativa evaluada en su totalidad al no aplicar layer skipping.
- Control de edad y anatomía mediante atributos físicos explícitos en el prompt positivo.
- Compatibilidad con flujos de ComfyUI (los PNG de ejemplo incluyen el workflow embebido en metadatos).
- Capacidades multilingües limitadas a inglés y chino según las etiquetas del modelo.
- No se documenta soporte de tool calling, agentes, visión de entrada ni modo de razonamiento.

## Casos de uso

- Retrato fotorrealista de estudio: el modelo está ajustado para piel natural y luz lateral o de contorno; se usaría con prompts que describan explícitamente la dirección y temperatura de la luz para obtener brillo realista en pómulos y nariz.
- Ilustración editorial con iluminación dramática: adecuado para escenas low-key con fuentes de luz opuestas, gracias a su ajuste específico en esquemas de luz complejos.
- Creación de personajes consistentes mediante repetición explícita de atributos: como cada generación es un arranque en frío, se usarían prompts con edad, género y rasgos físicos repetidos para mantener coherencia entre imágenes.
- Flujos de trabajo en ComfyUI: los workflows embebidos en los PNG de ejemplo permiten cargar el grafo exacto y reproducir los resultados con los ajustes recomendados.
- Generación de contenido para adultos bajo control de prompt: el modelo no tiene filtro integrado y responde literalmente, por lo que se usaría en entornos con verificación de edad y cumplimiento legal.
- Prototipado rápido de conceptos visuales con prompt negativo para artefactos: la rama negativa fuerte permite eliminar manos deformes, texto y marcas de agua sin sobrecargar el positivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 10,2 GB y el autor indica ejecución en bf16 con VAE en fp32, lo que sugiere requisitos en torno a 12-16 GB de VRAM para inferencia, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio podría caber en GPUs de gama alta con 16 GB o más, pero no hay dato oficial.
- Opciones de despliegue: ComfyUI (documentado con workflows embebidos); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MossCow (RomixERR) | no disponible | no aplica | sin benchmarks | apache-2.0 | Hugging Face, 0 descargas, 4 likes |
| OpenMOSS-Team/MOSS-Image-SFT (base) | no disponible | no aplica | sin benchmarks en la informacion | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo NSFW sin filtro de contenido integrado: puede generar desnudos y situaciones adultas incluso con prompts aparentemente inocentes.
- El autor declina toda responsabilidad sobre las imágenes generadas y advierte de la obligación de verificar la legalidad en la jurisdicción del usuario.
- Alta sensibilidad al prompt: el modelo es literal y no interpreta ni suaviza; la edad debe indicarse de forma numérica y con atributos físicos explícitos.
- Riesgo de resultados inestables entre semillas: el mismo prompt puede producir resultados muy distintos según la seed.
- Riesgo de alucinación visual: el autor advierte de que las personas generadas no existen y cualquier parecido con personas reales es accidental.
- El prompt negativo es más fuerte que en el modelo base al no aplicar layer skipping; negativos largos pueden eliminar atributos solicitados en el positivo.
- Idiomas limitados a inglés y chino; no se documenta soporte de otros idiomas.
- Sin benchmarks publicados ni métricas de calidad objetivas.
- Repositorio con 0 descargas y creado en diciembre de 2026: madurez y soporte comunitario muy limitados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido NSFW puede estar sujeto a restricciones legales adicionales según la jurisdicción.

## Enlaces

- Hugging Face: https://huggingface.co/RomixERR/MossCow
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Paper referenciado en tags (arxiv:2610.23374): https://arxiv.org/abs/2610.23374
