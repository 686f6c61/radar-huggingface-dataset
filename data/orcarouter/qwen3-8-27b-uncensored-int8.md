# orcarouter/Qwen3.8-27B-Uncensored-INT8

## Resumen

Qwen3.8-27B-Uncensored-INT8 es una cuantización de 8 bits del modelo Qwen3.8-27B, publicado por el usuario orcarouter sobre los pesos base de Qwen (Alibaba). Se trata de una variante "abliterated" y "uncensored", es decir, con las direcciones de rechazo eliminadas del espacio de activaciones, orientada explícitamente a red-teaming y pruebas de seguridad de IA. El modelo conserva la arquitectura multimodal del original: procesa imagen y texto (pipeline image-text-to-text) y mantiene capacidades de razonamiento, function calling y decodificación multi-token (MTP).

Con 27.360.627.952 parámetros reales en safetensors y un repositorio de 31,3 GB, la versión INT8 (W8A8, formato compressed-tensors) reduce a la mitad el peso frente a los pesos en bf16 y está pensada para servirse con vLLM. El contexto anunciado por el proveedor es de 262.000 tokens, con soporte de visión y tool calling a través de un endpoint compatible con OpenAI.

Su relevancia actual es doble: por un lado, ofrece a investigadores de seguridad un modelo de 27B sin alineamiento de rechazo para estudiar jailbreaks, sesgos y comportamientos adversarios; por otro, demuestra un pipeline de cuantización INT8 compatible con compressed-tensors y vLLM sobre una arquitectura híbrida reciente. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia qwen3_5, con decodificacion multi-token (MTP) |
| Parametros totales | 27.360.627.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.000 tokens (segun el proveedor) |
| Tipos de cuantizacion | INT8 W8A8 (compressed-tensors); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, 8-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal de la familia qwen3_5 que acepta entradas de imagen y texto y genera texto. La variante publicada por orcarouter aplica una cuantización INT8 con esquema W8A8 (pesos y activaciones en 8 bits) en formato compressed-tensors, lo que permite cargarla directamente en vLLM sin conversión adicional. El tag mtp sugiere que el modelo conserva el módulo de predicción multi-token del original, útil para decodificación especulativa y aceleración de inferencia.

Sobre el proceso de "abliteration" no se aporta detalle técnico en la información disponible: no se especifica qué direcciones de rechazo se han ablacionado, con qué dataset de calibración ni si hubo ajuste fino posterior. Tampoco se documentan el número de tokens de entrenamiento, la composición del corpus ni las etapas de RLHF/DPO del modelo base. Cualquier afirmación sobre el proceso de desalineamiento más allá de la etiqueta "uncensored/abliterated" sería especulativa.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento explícito: el modelo base soporta modo de pensamiento con etiquetas think, que esta variante conserva.
- Comprensión de imágenes (image-text-to-text): descripción, extracción de información y preguntas sobre imágenes.
- Function calling y tool calling, con salida estructurada compatible con endpoints OpenAI.
- Razonamiento multi-paso y uso en agentes, apoyado por la ventana de 262.000 tokens.
- Decodificación multi-token (MTP) para acelerar la generación.
- Comportamiento sin rechazo ante peticiones que el modelo base declinaría, por diseño de la variante.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo sirve como sujeto de prueba para medir robustez de filtros, detectar jailbreaks y comparar la eficacia de clasificadores de contenido frente a un modelo sin alineamiento de rechazo.
- Investigación sobre sesgos y toxicidad: al eliminar las capas de rechazo, permite estudiar qué representaciones internas subyacen a comportamientos sesgados sin que la negativa del modelo enmascare la respuesta.
- Análisis de documentos con imágenes: con 262.000 tokens de contexto y entrada visual, se puede usar para extraer datos de informes escaneados, facturas o capturas de pantalla en pipelines internos.
- Asistente de código en entornos controlados: el soporte de function calling y contexto largo permite integrarlo en herramientas de revisión de parches o generación de tests dentro de un sandbox.
- Automatización de agentes con herramientas: la combinación de tool calling, MTP y contexto extendido encaja en flujos multi-paso que consultan APIs y mantienen estado durante sesiones largas.
- Evaluación comparativa de cuantizaciones: al ser un INT8 W8A8 de un modelo de 27B, sirve para medir la degradación de calidad y el ahorro de VRAM frente a bf16 en tareas de razonamiento y visión.
- Generación de datos sintéticos adversarios: útil para construir datasets de entrenamiento de clasificadores de seguridad con ejemplos que un modelo alineado no produciría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 28-31 GB solo para pesos INT8; con caché KV para 262.000 tokens la huella crece de forma significativa y conviene limitar la longitud efectiva o usar cuantización de caché.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB para contexto largo; una RTX 4090 de 24 GB no basta para los pesos INT8 completos sin offloading.
- GPU de consumo: no cabe en 24 GB en INT8; sería necesaria una cuantización adicional a 4 bits (no publicada en este repo) para GPUs de consumo de gama alta.
- Despliegue: vLLM es la opción natural por el formato compressed-tensors W8A8; también es posible servir los pesos con TGI o transformers, aunque con menor throughput. llama.cpp/Ollama requerirían una conversión a GGUF no disponible en este repositorio (existe una variante separada en Ollama del mismo autor).
- Latencia y throughput: no disponibles; la presencia de MTP debería mejorar la velocidad de decodificación respecto a un transformer estándar del mismo tamaño, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| orcarouter/Qwen3.8-27B-Uncensored-INT8 | 27,36B | 262.000 | Imagen + texto | apache-2.0 | Gated |
| Qwen/Qwen3.8-27B (base) | 27,36B | no disponible en la informacion | Imagen + texto | apache-2.0 | Publico |
| orcarouter/Qwen3.8-27B-Uncensored (Ollama) | 27,36B | 262.000 | Imagen + texto | apache-2.0 | Publico en Ollama |

La comparación relevante es frente al modelo base: misma arquitectura y tamaño, pero con alineamiento de rechazo intacto y pesos presumiblemente en bf16, lo que duplica el requisito de VRAM. La variante Ollama del mismo autor ofrece los mismos pesos en formato GGUF para despliegue local. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con otras familias.

## Limitaciones y advertencias

- Modelo sin alineamiento de rechazo: puede generar contenido dañino, ilegal o sexualmente explícito; no debe exponerse a usuarios finales sin filtros externos.
- Riesgo elevado de alucinación, agravado por la eliminación de negativas: el modelo puede afirmar con seguridad información falsa en lugar de declinar.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La cuantización INT8 puede degradar ligeramente la calidad frente a bf16, especialmente en tareas de razonamiento matemático y visión; no se aportan métricas de esa degradación.
- Acceso restringido en Hugging Face: es necesario aceptar condiciones y disponer de token autenticado para descargar.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo del contenido generado.
- No se documenta el proceso de abliteration ni la calibración de la cuantización, lo que dificulta reproducir o auditar el modelo.
- Uso previsto por el autor: red-teaming y pruebas de seguridad; emplearlo en producción orientada a usuarios requiere capas adicionales de moderación.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-INT8)
- [Modelo base Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Variante Ollama del mismo autor](https://ollama.com/orcarouter/Qwen3.8-27B-Uncensored)
- [OrcaRouter (sitio principal)](https://www.orcarouter.ai/)
- [Documentacion de OrcaRouter](https://docs.orcarouter.ai/introduction)
- [Obtencion de API key en OrcaRouter](https://docs.orcarouter.ai/getting-started/get-api-key)
