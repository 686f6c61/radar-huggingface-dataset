# VixoStudio/WinLLM-Vela-1.0-GGUF

## Resumen
WinLLM Vela 1.0 es un paquete GGUF publicado por VixoStudio dentro de su línea WinLLM, orientado a actuar como capa de visión (VLM) en dispositivos móviles de gama media con 8 GB de RAM (umbral mínimo aproximado de 6,5 GB). No es un modelo entrenado por VixoStudio: reempaqueta los pesos ya cuantizados de `mlabonne/gemma-3-4b-it-abliterated` (basado en Gemma 3 4B, 4,3 mil millones de parámetros) junto con el proyector de visión `mmproj` oficial de Gemma 3 4B, sin reentrenamiento adicional.

El modelo procesa fotografías, capturas de pantalla, documentos y recibos, y devuelve descripciones o texto reconocido que se pasa a la capa textual de la línea WinLLM. Su relevancia ahora es práctica: ofrece un VLM funcional en formato GGUF con pesos Q4_K_M (2,32 GiB) más un proyector F16 (811,80 MiB), totalizando unos 3,11 GiB, ejecutable con llama.cpp/libmtmd en equipos con RAM modesta.

La arquitectura es Gemma 3 (transformer multimodal) con plantilla de chat Gemma (`<start_of_turn>` / `<end_of_turn>`), contexto recomendado de 2048 tokens (máximo 4096) y soporte de ruso e inglés. La licencia heredada es Gemma Terms of Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 multimodal (transformer + torre de visión Gemma 3, `clip.projector_type=gemma3`) |
| Parametros totales | 4,3 mil millones (4 300 079 472 según la model card; 3 880 263 168 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens recomendado; máximo 4096 |
| Tipos de cuantizacion | Q4_K_M (modelo principal); F16 (proyector mmproj) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | GGUF (llama.cpp / libmtmd); archivo principal 2 489 894 304 bytes, mmproj 851 251 104 bytes |
| Tamaño total del repo | ~3,3 GB (paquete ~3,11 GiB) |
| Pipeline | image-text-to-text |
| Modelo base | `mlabonne/gemma-3-4b-it-abliterated` |
| Plantilla de prompt | `gemma` (`<start_of_turn>` / `<end_of_turn>`) |
| Tokens por imagen | 256 tokens (imagen Gemma 3) |
| SHA-256 modelo | `1b18347ba3e998aa2fd4e21172369daa2f772aa0a228e3ed9136378346ccf3b7` |
| SHA-256 mmproj | `8c0fb064b019a6972856aaae2c7e4792858af3ca4561be2dbf649123ba6c40cb` |

## Arquitectura y entrenamiento
El modelo corresponde a Gemma 3 4B en su variante instruct y "abliterated" (ablación de direcciones de rechazo realizada por mlabonne). La parte de visión es la torre nativa de Gemma 3 4B con proyector `gemma3` (439 tensores), puesta a disposición como archivo `mmproj` en F16. En llama.cpp se integra a través de `libmtmd` con `PROJECTOR_TYPE_GEMMA3`; las imágenes se codifican con el preprocesador de Gemma 3 usando las etiquetas de imagen `<start_of_image>` y `<end_of_image>`.

VixoStudio declara estado "base": no ha habido entrenamiento ni ajuste fino adicional. La publicación consiste en renombrar y empaquetar GGUF procedentes de `bartowski/mlabonne_gemma-3-4b-it-abliterated-GGUF` (Q4_K_M del modelo y mmproj F16). El SHA-256 del mmproj coincide bit a bit con el proyector oficial de `ggml-org/gemma-3-4b-it-GGUF`, lo que confirma que la ablación de la parte textual no altera la torre de visión. No se publica un mmproj Q8_0 porque, según la model card, provocaba cierres anómalos de llama.cpp al codificar imágenes en pruebas en PC. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO más allá de lo indicado para el modelo base Gemma 3.

## Capacidades
- Generación de texto multilingüe en ruso e inglés con plantilla de chat Gemma.
- Entrada multimodal imagen + texto (pipeline image-text-to-text): descripción de fotografías, capturas de pantalla, documentos y recibos.
- Reconocimiento y transcripción de texto presente en imágenes (OCR aproximado por descripción).
- Conversación multi-turno básica con ventana de 2048 tokens (ampliable a 4096).
- Uso como capa de visión previa a una modelo textual (arquitectura de dos etapas de la línea WinLLM).
- Compatibilidad con `llama-mtmd-cli`, `llama-server` y API HTTP compatible con OpenAI (`--jinja`).
- No se documentan soporte explícito de tool calling, agentes o modo de razonamiento extendido (etiquetas think); no disponible.

## Casos de uso
- Captura y transcripción de recibos o facturas en móvil: el modelo recibe la foto y devuelve el texto reconocido, que se pasa a la modelo textual para estructurarlo; encaja por su tamaño Q4_K_M (~2,32 GiB) y su contexto de 2048 tokens.
- Accesibilidad para personas con discapacidad visual: descripción de fotografías y capturas con el proyector F16 y llama-mtmd-cli, aprovechando la compatibilidad con ruso e inglés.
- Asistente de documentación bajo demanda: extracción de texto de capturas y documentos escaneados en un dispositivo de 8 GB de RAM, con el modelo frail como capa perceptiva.
- Análisis de contenidos visuales en dispositivos sin GPU dedicada: el paquete Q4_K_M + F16 mmproj (~3,11 GiB) permite inferencia en CPU con llama.cpp y memoria modesta.
- Integración en backend local con API OpenAI-compatible: `llama-server --mmproj` expone un endpoint image-text-to-text utilizable por aplicaciones existentes.
- Clasificación y etiquetado de imágenes en lote para prototipos o pruebas internas: descripciones generadas a partir de imágenes, con la advertencia de que no hay benchmarks publicados que respalden precisión.
- Pruebas de pipelines multimodales en entornos con restricciones de licencia: al heredar Gemma Terms of Use, debe revisarse el cumplimiento antes de producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluación de visión (por ejemplo, MMMU o DocVQA) para este paquete GGUF. Tampoco se publican latencias o throughput medidos.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: ~3,11 GiB de archivos (Q4_K_M 2,32 GiB + mmproj F16 811,80 MiB); RAM recomendada 8 GB, mínimo ~6,5 GB según el autor.
- El autor indica que en dispositivos con 6 GB de RAM se recomienda la capa ligera WinLLM Glint 1.0 (SmolVLM-500M-Instruct) en lugar de Vela.
- GPU: no disponibles recomendaciones específicas (A100, H100, RTX 4090, etc.) en la información.
- Compatibilidad con GPU consumer: no confirmada en la model card; la ejecución documentada es con llama.cpp (`-ngl auto`), que permite descarga a CPU.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server` con `--mmproj --jinja`); compatibilidad con vLLM, TGI u Ollama no documentada.
- Latencia y throughput: no disponible.
- Nota técnica: se recomienda -c 2048 por defecto (imagen Gemma 3 de 256 tokens); ampliable a 4096 si hay RAM libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WinLLM Vela 1.0 | 4,3B (model card) / 3,88B (metadatos Hub) | 2048 (max 4096) | Si (mmproj F16) | Gemma Terms of Use | GGUF en Hugging Face |
| mlabonne/gemma-3-4b-it-abliterated | ~4B | Base Gemma 3 4B | Si (proyector oficial) | Gemma Terms of Use | Pesos originales y GGUF de bartowski |
| WinLLM Glint 1.0 (SmolVLM-500M-Instruct) | ~500M | no disponible | Si | no disponible | Referido en la model card para equipos de ~2 GB/6 GB |
| Gemma 3 4B it oficial (ggml-org GGUF) | ~4B | Base Gemma 3 4B | Si (mmproj-model-f16) | Gemma Terms of Use | GGUF oficial |

Debe tenerse en cuenta que Vela 1.0 es, en la práctica, una redistribución de Gemma 3 4B abliterated con el proyector oficial, por lo que su comparación directa con esos artefactos resulta más pertinente que con modelos de otra familia.

## Limitaciones y advertencias
- Modelo "base" reempaquetado: no ha habido ajuste fino; el comportamiento depende de la base abliterada y la ablación puede alterar la respuesta a peticiones sensibles.
- Riesgo de alucinación relevante en descripción de imágenes y transcripción de documentos, sin métricas publicadas que lo cuantifiquen.
- Contexto corto: 2048 tokens recomendado y 4096 máximo; una imagen consume 256 tokens, lo que limita prompts largos o conversaciones extensas.
- Idiomas documentados solo ruso e inglés; comportamiento en castellano no evaluado.
- Licencia Gemma Terms of Use: existen restricciones y obligaciones para uso comercial y redistribución; debe revisarse antes de producción. El autor original y la licencia de los pesos se mantienen.
- El mmproj Q8_0 no se publica por fallos de llama.cpp al codificar imágenes en pruebas del autor; usar la versión F16.
- Requiere `--jinja` si no hay plantilla de chat embebida o si se usa plantilla externa.
- Compatibilidad con servidores de inferencia distintos de llama.cpp no documentada.
- Los metadatos del Hub difieren de la model card en el recuento de parámetros (3,88B frente a 4,3B), lo que conviene verificar antes de dimensionar despliegues.

## Enlaces
- Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Vela-1.0-GGUF
- Modelo base: https://huggingface.co/mlabonne/gemma-3-4b-it-abliterated
- GGUF de origen (bartowski): https://huggingface.co/bartowski/mlabonne_gemma-3-4b-it-abliterated-GGUF
- GGUF oficial Gemma 3 4B: https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF
- Modelo oficial Gemma 3 4B: https://huggingface.co/google/gemma-3-4b-it
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
