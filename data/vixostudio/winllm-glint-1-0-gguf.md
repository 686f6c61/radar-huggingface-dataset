# VixoStudio/WinLLM-Glint-1.0-GGUF

## Resumen

WinVLM Glint 1.0 es una publicacion en formato GGUF de la familia WinVLM creada por VixoStudio a partir de la modelo multimodal `HuggingFaceTB/SmolVLM-500M-Instruct` (familia SmolVLM/Idefics3). No se ha realizado ningun ajuste fino: VixoStudio ha empaquetado y renombrado los cuantos GGUF de la modelo base (Q4_K_M para el modelo principal y Q8_0 para el proyector de vision mmproj) bajo la marca WinVLM.

Con 409.252.800 parametros en los pesos del Hub (la model card indica 507.482.304, 0,5B), su proposito es actuar como capa de vision ligera en dispositivos de bajos recursos, en torno a 2 GB de RAM, como telefonos de gama baja. El modelo observa imagenes (fotos, capturas de pantalla, documentos) y produce una descripcion breve o texto reconocido que se pasa a la modelo de texto principal de la linea WinLLM.

Es relevante ahora por su huella minima: el repositorio ocupa 0,4 GB y el conjunto de ambos ficheros suma unos 392,95 MiB, lo que permite inferencia multimodal local en llama.cpp con `libmtmd` en hardware muy modesto. La licencia es Apache-2.0, heredada de la modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo SmolVLM (Idefics3); `general.architecture=llama` en el GGUF principal; proyector `clip` con `clip.projector_type=idefics3` |
| Parametros totales | 409.252.800 (metadatos del Hub); 507.482.304 segun la model card (0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens recomendada (maximo 4096) |
| Tipos de cuantizacion | Q4_K_M (modelo principal, `general.file_type=15`) y Q8_0 (mmproj) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no publicado en este repo) |

## Arquitectura y entrenamiento

WinVLM Glint 1.0 no tiene entrenamiento propio: es una redistribucion byte a byte de la modelo base `HuggingFaceTB/SmolVLM-500M-Instruct` y de su proyector de vision mmproj. El GGUF principal proviene de `mradermacher/SmolVLM-500M-Instruct-GGUF` (`SmolVLM-500M-Instruct.Q4_K_M.gguf`) y el proyector de `ggml-org/SmolVLM-500M-Instruct-GGUF` (`mmproj-SmolVLM-500M-Instruct-Q8_0.gguf`); solo se han renombrado los ficheros, con SHA-256 identicos a los originales (LFS).

La arquitectura base es SmolVLM/Idefics3: un transformador de lenguaje pequeno acoplado a un codificador visual y a un proyector de vision que procesa las imagenes mediante tiles Idefics3 (tokens `<row_%d_col_%d>` y `<fake_token_around_image>`, con etiquetas think segun el formato de prompt `smolvlm`). El proyector contiene 198 tensores y usa tipo de proyectors `idefics3` en `libmtmd` de llama.cpp v1.2.0. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Entrada multimodal imagen + texto (pipeline `image-text-to-text`): descripcion breve de fotos, capturas de pantalla y documentos.
- Reconocimiento de texto en imagenes (OCR) basico, orientado a pasar el contenido a la modelo de texto WinLLM.
- Generacion de texto y conversacion en formato instruct con plantilla `smolvlm`.
- Soporte de vision en llama.cpp mediante `--mmproj` y `libmtmd` (tipo de proyectors `idefics3`).
- Idioma ruso e ingles.
- Compatible con endpoints y API HTTP compatible con OpenAI via `llama-server --jinja`.
- No se documentan capacidades de tool calling, agentes, modo thinking avanzado ni audio.

## Casos de uso

- Lectura de documentos en movil de gama baja: el modelo procesa una foto de un documento y devuelve el texto o una descripcion que la modelo WinLLM puede consumir; encaja por su requisito de unos 2 GB de RAM.
- Descripcion de imagenes en apps de accesibilidad: con 2048 tokens de contexto y tiles Idefics3 puede generar descripciones cortas de fotos para lectores de pantalla en dispositivos economicos.
- Clasificacion rapida de capturas de pantalla: al recibir una captura de logs o errores produce un resumen textual que se reenvia a un modelo textual para diagnostico.
- Preprocesado OCR en pipelines locales con llama.cpp: ejecucion via `llama-mtmd-cli` para extraer texto de imagenes antes de un modelo mayor, reduciendo carga en el dispositivo.
- Servidor HTTP ligero en entornos embebidos: `llama-server` con `--mmproj` y `--jinja` expone un endpoint compatible con OpenAI para clientes que envian imagenes.
- Pruebas de concepto de prototipos multimodales en Raspberry Pi o Android de gama baja: el repo de 0,4 GB y la cuantizacion Q4_K_M permiten iterar localmente sin GPU dedicada.
- Traduccion asistida de imagenes entre rusos e ingles: al cubrir ambos idiomas y la tarea de vision, puede describir o transcribir imagenes en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 2 GB de RAM recomendados por la model card; tamano total de pesos de unos 392,95 MiB (303.252.160 bytes Q4_K_M + 108.783.360 bytes mmproj Q8_0).
- GPU recomendadas: no se especifican; por tamano cabe en cualquier GPU consumer moderna con al menos 1-2 GB libres.
- Cabe en GPU consumer: si, incluidas GTX 1050/1650, RX 6400 y superiores; tambien en CPU y dispositivos moviles.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` y `llama-server` con `--mmproj --jinja -c 2048 -ngl auto`), `libmtmd` v1.2.0; no se documenta soporte en vLLM, TGI, Ollama ni otros.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WinVLM Glint 1.0 | 0,5B (~409M en Hub) | 2048 (max 4096) | Apache-2.0 | GGUF en VixoStudio |
| HuggingFaceTB/SmolVLM-500M-Instruct | ~500M | no disponible | Apache-2.0 | safetensors en HuggingFace |
| WinVLM Lumen 1.0 (linea WinVLM) | base SmolVLM2-2.2B | no disponible | no disponible | linea WinVLM |
| WinVLM Vela 1.0 (linea WinVLM) | base Gemma 3 4B abliterated | no disponible | no disponible | linea WinVLM |

El modelo base SmolVLM-500M-Instruct es el equivalente directo sin cuantizar; Lumen y Vela son alternativas de la misma linea para dispositivos de 8 GB de RAM, con modelos base mayores (SmolVLM2-2.2B y Gemma 3 4B abliterated respectivamente).

## Limitaciones y advertencias

- Modelo muy pequeno (0,5B parametros): describe escenas simples de forma fiable pero tiene capacidad limitada en tareas complejas, segun la propia model card, que no detalla el alcance de sus fallos.
- Riesgo de alucinacion: la model card advierte de que puede equivocarse e inventar hechos y citas; conviene verificar informacion importante.
- No es una modelo abliterated ni ajustada para resistirse a rechazos; su comportamiento es el de la base instruct.
- Soporte linguistico documentado solo para ruso e ingles; el rendimiento en castellano no esta especificado.
- Contexto limitado a 2048 tokens recomendados (4096 maximo), lo que restringe conversaciones largas y documentos extensos.
- Uso comercial: permitido por Apache-2.0 siempre que se conserven los avisos de copyright y el texto de la licencia.
- Requiere cargar el proyector mmproj por separado (`--mmproj`) para el modo vision; sin el solo funciona como modelo de texto.
- La model card original contiene un parrafo de limitaciones truncado ("...pero плохо"); no hay mas detalles publicados.

## Enlaces

- Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Glint-1.0-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct
- Origen del GGUF principal: https://huggingface.co/mradermacher/SmolVLM-500M-Instruct-GGUF
- Origen del proyector mmproj: https://huggingface.co/ggml-org/SmolVLM-500M-Instruct-GGUF
- Repositorio renombrado (referencia en la model card): https://huggingface.co/VixoStudio/WinVLM-Glint-1.0-GGUF
