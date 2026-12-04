# render-attribution/RA-GRPO-SVG-Code-4B

## Resumen

RA-GRPO-SVG-Code-4B es un adaptador LoRA sobre el modelo multimodal VFIG-4B (4B parámetros) desarrollado por el grupo render-attribution. Su función concreta es convertir una imagen en código SVG ejecutable: dado un PNG o JPEG, el modelo genera el marcado vectorial que reproduce el contenido visual. El adaptador se entrena con una variante de GRPO denominada RA-GRPO (render-attribution GRPO), que asigna crédito a nivel de token en función de cómo se renderiza cada elemento del SVG generado y de su correspondencia con el elemento de referencia.

La innovación central es el mecanismo de atribución: cada elemento renderizado del SVG se rastrea hasta el fragmento de código que lo dibujó, se empareja con el elemento de referencia que debería reproducir y se puntúa. Esa puntuación se estandariza sobre las 8 muestras del grupo y se mezcla al 50 % con la ventaja GRPO convencional. El adaptador se ha entrenado durante 150 pasos con rango 32 sobre el modelo de lenguaje del VFIG-4B.

El modelo es relevante para tareas de image-to-code donde la fidelidad estructural del SVG importa más que la mera similitud pixel a pixel: según la model card, conserva el 53 % de los grupos de referencia (frente al 40 % de GRPO con la misma recompensa) y sus programas requieren menos cambios de código para las ediciones descritas en el paper. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32 sobre el modelo de lenguaje) sobre el modelo multimodal VFIG-4B; pipeline image-text-to-text |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16 384 tokens (max_model_len usado en la configuración de vLLM de la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, repo de 0,3 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sin fusionar (unmerged) sobre VFIG-4B, un modelo multimodal de 4B parámetros con capacidad image-text-to-text. El LoRA tiene rango 32 y se aplica sobre el modelo de lenguaje del base. El entrenamiento consiste en 150 pasos de RA-GRPO, una variante de optimización por política con recompensa que incorpora crédito a nivel de token derivado del renderizado.

El mecanismo de atribución funciona en tres fases: (1) se renderiza el SVG generado y se identifica cada elemento visual; (2) se rastrea cada elemento hasta los tokens de código que lo produjeron; (3) se empareja con el elemento de referencia correspondiente y se puntúa la coincidencia. La puntuación resultante se estandariza sobre las 8 muestras del grupo y se combina al 50 % con la ventaja GRPO estándar. La recompensa combina además un componente code-aware. El paper de referencia es "Who Drew That Pixel? Fine-Grained Visual Attribution for Image-to-Code Generation and Editing" (Wang, Ma, Krishna, Cho; arXiv:2612.00307).

## Capacidades

- Generación de código SVG a partir de una imagen (image-to-code), con viewBox ajustado a las dimensiones de la imagen de entrada.
- Reproducción de elementos vectoriales (formas, trazos, rellenos) con atribución estructural a nivel de elemento.
- Edición de código SVG: los programas generados requieren menos cambios para las ediciones evaluadas en el paper.
- Decodificación determinista recomendada (temperature 0, max_tokens 6144, repetition_penalty 1.0) para reproducir los resultados del paper.
- Integración con vLLM mediante LoRARequest con max_lora_rank 32 y enforce_eager.
- Soporte de entrada multimodal imagen + texto a través del pipeline image-text-to-text del modelo base.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking.

## Casos de uso

- Vectorización automática de logotipos e iconos: el modelo convierte un PNG de un icono en SVG editable, lo que permite a un equipo de diseño partir de un código limpio en lugar de trazar a mano; la atribución por elemento ayuda a conservar la estructura de formas y trazos.
- Reconstrucción de diagramas técnicos: a partir de una captura de un diagrama de flujo o esquema, el modelo genera el SVG correspondiente con viewBox ajustado, listo para insertar en documentación o wikis internas.
- Generación de ilustraciones vectoriales para web: sustituir imágenes raster por SVG en interfaces para reducir peso y permitir escalado; el adaptador está pensado para producir código que renderiza de forma fiel.
- Edición iterativa de SVG existentes: dado que el paper reporta que los programas generados necesitan menos cambios de código para las ediciones, encaja en flujos donde un humano revisa y modifica el SVG generado.
- Automatización de pipelines de diseño: integración en un servicio con vLLM que recibe imágenes por API y devuelve SVG, con decodificación determinista para resultados reproducibles.
- Investigación en RL con recompensas visuales: el adaptador y el código de entrenamiento (train/configs/svg_code.yaml ragrpo) sirven como referencia reproducible para estudiar atribución de crédito a nivel de token en tareas image-to-code.
- Conversión de material educativo: transformar figuras raster de apuntes o libros en SVG escalables y editables para plataformas de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas del paper: retención del 53 % de los grupos de referencia (frente al 40 % de GRPO con la misma recompensa) y el menor número de cambios de código para las ediciones evaluadas. Las tablas completas están en el paper (arXiv:2612.00307), no en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ejecutarse sobre VFIG-4B en precisión completa, el modelo base de 4B requiere del orden de 8-10 GB en bf16/fp16 más el adaptador (0,3 GB). Con cuantización del base (4 bits) podría reducirse a unos 3-4 GB, aunque no se documenta soporte de cuantización para este adaptador.
- GPU recomendadas: no especificadas en la model card; por tamaño del base, una GPU con 16 GB o más (RTX 4090, A100, H100) es un punto de partida razonable, sin confirmación del autor.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con el base en bf16; no confirmado.
- Despliegue: vLLM con enable_lora=True, max_lora_rank=32, max_model_len=16384 y enforce_eager=True, según el ejemplo de la model card. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles. La configuración de decodificación del paper usa max_tokens 6144, lo que implica generaciones largas y coste de inferencia considerable por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RA-GRPO-SVG-Code-4B | LoRA sobre base 4B | 16 384 | Image-to-SVG con RA-GRPO | CC-BY-4.0 | Hugging Face (20 descargas) |
| VFIG-4B (base) | 4B | No disponible | Image-to-code multimodal | No disponible | Hugging Face (XunmeiLiu/VFIG-4B) |
| GRPO con la misma recompensa (línea base del paper) | Base 4B | 16 384 | Image-to-SVG sin atribución | No aplica | Solo en el paper |
| Alternativas image-to-SVG de código abierto | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos en la información proporcionada para cuantificar la diferencia frente a VFIG-4B o frente a otros modelos image-to-SVG.

## Limitaciones y advertencias

- El adaptador debe aplicarse sin fusionar sobre VFIG-4B; no es un modelo autónomo y depende del base para funcionar.
- Entrenamiento corto (150 pasos) y dataset no documentado en la model card: el riesgo de sobreajuste a la distribución del paper es real y no se han publicado evaluaciones fuera de ella.
- No se documentan idiomas soportados ni evaluación multilingüe; el prompt de ejemplo está en inglés.
- Riesgo de alucinación estructural: el modelo puede generar elementos SVG que no corresponden a la imagen de entrada, especialmente en escenas complejas; la atribución mejora la fidelidad pero no la garantiza.
- La decodificación recomendada es determinista (temperature 0) con hasta 6144 tokens, lo que implica latencia alta por imagen y coste de inferencia significativo en producción.
- No hay información sobre sesgos; al ser un modelo de conversión imagen-código, el riesgo de sesgo se traslada a la fidelidad de la representación de figuras humanas o símbolos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene verificar la licencia del modelo base VFIG-4B, que no está declarada en la información disponible y podría imponer condiciones adicionales.
- El repositorio tiene 20 descargas y 0 likes: ecosistema muy reducido, sin validación independiente conocida.
- No se documentan cuantizaciones ni soporte en llama.cpp/Ollama, lo que limita el despliegue en entornos sin vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/render-attribution/RA-GRPO-SVG-Code-4B
- Modelo base VFIG-4B: https://huggingface.co/XunmeiLiu/VFIG-4B
- Paper: https://arxiv.org/abs/2612.00307
- Código: https://github.com/render-attribution/render-attribution
- Página del proyecto: https://render-attribution.github.io
