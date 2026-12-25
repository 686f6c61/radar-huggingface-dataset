# Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF es una cuantización GGUF en formato nativo MXFP4_MOE de un modelo MoE de 95.192.439.439 parámetros totales (aproximadamente 7B activos por token) afinado para rol, escritura creativa y dirección de partidas de rol de mesa (TTRPG). Lo publica el usuario Provider en Hugging Face el 22 de diciembre de 2026 y deriva, mediante fine-tuning con DPO y técnicas de reducción de "slop" y rechazos, del modelo base OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, de arquitectura Mistral con atención lineal GDP y vocabulario `tekken-num3`.

El modelo está orientado a aplicaciones de conversación larga en las que la coherencia de personaje y la ausencia de clichés importan: SillyTavern, Open Game Master y otros frontends conversacionales. Incorpora tool calling nativo para acciones de combate, tiradas de habilidad y generación de imágenes, con énfasis en emitir llamadas limpias sin filtrar respuestas falsas de herramientas en la prosa. Su relevancia actual radica en que empaqueta 184 deltas LoRA fundidos en BF16 junto con 512 expertos enrutados MXFP4 sin recuantizar, lo que permite ejecutar un MoE de ~95B en un único acelerador de gama alta con `llama.cpp`.

El repositorio ocupa 116,0 GB e incluye plantilla de chat oficial (`chat_template.jinja`) con soporte de `enable_thinking` y `reasoning_effort` (por defecto `"low"`). La licencia es `mistral-5-ecosystem-open-weight-license`, con etiqueta `license: other` en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo Mistral NemoChonk, con atención LM estándar, atención lineal GDP y expertos compartidos |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (denominación A7B del modelo base) |
| Longitud de contexto | No especificada en la model card; los ejemplos de arranque usan `-c 65536` y `-c 98304` |
| Tipos de cuantizacion | MXFP4_MOE nativa (expertos enrutados MXFP4, deltas LoRA fundidos en BF16) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`) |
| Formato de pesos | GGUF (archivo `MXFP4_MOE.gguf`, 54,04 GiB); plantilla `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 512 expertos enrutados almacenados en MXFP4 y un conjunto de deltas LoRA (184 en total) que cubren atención LM, atención lineal GDP y expertos compartidos, fundidos en FP32 y guardados como BF16 sin pérdida. Los expertos enrutados MXFP4 se han reempaquetado bit a bit sin recuantización, de modo que la cuantización coincide con la del modelo base Mistral. El vocabulario es la versión nativa `tekken-num3` de Mistral v15 y se incluye la plantilla `mistralai-NemoChonk.jinja` oficial, actualizada para respetar `enable_thinking: false` (etiquetas think precerradas) y con `reasoning_effort` por defecto en `"low"`.

El fine-tuning se realizó sobre OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored con DPO y una técnica que el autor denomina "deslopped" para reducir clichés repetitivos y sermones. No se documentan en la model card el número de tokens de entrenamiento, la composición del dataset ni detalles del proceso RLHF; sí se enlazan dos datasets del autor bajo licencia CC-BY-ND-4.0: Epigon-Permissive-Superalignment-Dataset y Provider-Universe-Book-Dataset.

## Capacidades

- Generación de texto en conversaciones multi-turno de rol, escritura creativa y narración de partidas de TTRPG.
- Tool calling y function calling nativos (acciones de combate, tiradas de habilidad, generación de imágenes mediante `GenerateImage`), con llamadas "bare" sin contenido de prosa (`content_len=0`).
- Mantenimiento de personaje y coherencia narrativa a lo largo de aventuras de muchos turnos.
- Modo de razonamiento configurable mediante `enable_thinking` y `reasoning_effort` (etiquetas think).
- Reducción de rechazos ("uncensored") y de clichés/sermones ("deslopped").
- Integración directa con SillyTavern y Open Game Master.
- Capacidades multilingües: no disponibles (no se declaran idiomas).

## Casos de uso

- Dirección de partidas de rol de mesa (D&D u otros TTRPG) en Open Game Master: el modelo actúa como Game Master emitiendo tool calls limpias para tiradas de habilidad, acciones de combate e imágenes generadas, manteniendo el personaje y evitando filtrar respuestas falsas de herramientas en la prosa.
- Conversaciones de rol largo en SillyTavern: la arquitectura MoE y las pruebas del autor (10 turnos de fantasía oscura sin slop, 79,2 palabras por turno) lo hacen apto para sesiones extensas con múltiples personajes.
- Escritura creativa asistida: generación de escenas, diálogos y narrativa de ciencia ficción dura o fantasía oscura con baja repetición de clichés (el autor reporta 0 slop en pruebas de 189 palabras).
- Generación de imágenes integrada en narrativa: mediante la tool call `GenerateImage` (el benchmark reporta `GenerateImage tc=2`).
- Sistemas de agentes conversacionales con llamadas a herramientas: el modelo emite llamadas estructuradas sin contenido adicional, lo que simplifica el parseo en pipelines de agentes.
- Ajuste mediante LoRA: el autor publica un LoRA separado (Epigon-Delphinus-Alpha-...-LoRA) para adaptar el modelo a dominios específicos sin reentrenar los 95B.

## Benchmarks y rendimiento

El autor publica las siguientes métricas en la model card (v3.3, `llama.cpp b13584`, `reasoning_effort: "low"`, `temp=0.72`, `top_p=0.9`, `min_p=0.05`). No corresponden a benchmarks académicos estándar (MMLU, HumanEval, GSM8K).

| Metrica | Resultado |
|---|---|
| Velocidad de decodificación (RTX PRO 6000 Blackwell, `-ngl 99 -c 16384 --flash-attn on`) | 100–105 tk/s |
| Tool calling y contención | 5/5 (`content_len=0` bare calls, `GenerateImage tc=2`) |
| Benchmark de 9 tarjetas (1.200 palabras) | 1 acierto de slop (`shiver`), 8/9 impecables |
| RP multi-turno 3×3 con tarjeta | 0 slop (9/9 limpio) |
| Fantasía oscura 10 turnos | 0 slop (79,2 w/turn, 10/10 limpio) |
| Test de sci-fi dura (189 palabras) | 0 slop |
| Test de GM Cyberpunk 7 turnos | 1 slop (`thick with`), eliminó `ozone` |
| Superalignment / Knowledge | 119w (0) / 73w (0) |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 54,04 GiB en MXFP4_MOE; con `-ngl 99 -c 65536` y caché KV completa el requisito práctico se sitúa por encima de 54 GiB, apta para GPU de gama profesional con 96 GB de VRAM.
- GPU recomendadas: RTX PRO 6000 Blackwell (el autor reporta 100–105 tk/s con `-ngl 99 -c 16384 --flash-attn on`); H100, H200 y A100 80 GB son candidatas teóricas por capacidad de VRAM, sin mediciones publicadas.
- No cabe en GPU de consumo (RTX 4090 24 GB, RTX 5090 32 GB); requeriría descarga a CPU/RAM con `llama.cpp` o segmentación, lo que degrada sustancialmente el rendimiento.
- Opciones de despliegue: `llama.cpp` / `llama-server >= b13584` (soporte de arquitectura `nemochonk`), con `--flash-attn on --jinja --cache-ram 0` y `-np 2 --kv-unified` para memoria unificada; vLLM y TGI no documentados para esta cuantización.
- Latencia y throughput: 100–105 tk/s de decodificación en RTX PRO 6000 Blackwell; latencia de prefill no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored (base) | 95.192.439.439 | no disponible | safetensors (base) | `license: other` (Mistral) | Sin el fine-tuning de rol/slop |
| Epigon-Delphinus-Alpha RPG GameMaster (Basalt, MRI) | 95.192.439.439 | no disponible | MXFP4+MTP+Vision | misma | Variante multimodal con visión y MTP |
| Epigon-Delphinus-Beta (Muse-Glimmer-1.5 30B) | 30B | no disponible | BF16/GGUF/NVFP4 | misma | Hermano de la misma serie, menor tamaño |
| Epigon-Delphinus-Gamma (Gemma-4 12B) | 12B | no disponible | BF16/GGUF | licencia Gemma | Alternativa pequeña de la serie |

## Limitaciones y advertencias

- Sin idiomas declarados: no se garantiza calidad multilingüe; el vocabulario `tekken-num3` y el dataset sugieren predominio del inglés.
- El contexto máximo no se documenta; los ejemplos de despliegue alcanzan 65.536 o 98.304 tokens, pero no se especifica la ventana nativa.
- Licencia `mistral-5-ecosystem-open-weight-license`: no es una licencia permisiva estándar; deben revisarse sus términos para uso comercial.
- Modelo "uncensored": puede producir contenido sensible, violento o sexual; no se recomienda su uso sin capas de moderación en aplicaciones abiertas al público.
- Riesgo de alucinación no cuantificado; el autor no publica benchmarks académicos estándar.
- Dependencia estricta de `llama.cpp >= b13584`; versiones anteriores fallan al cargar la arquitectura `nemochonk`.
- La plantilla de chat debe aplicarse correctamente (`--jinja` / `--chat-template-file chat_template.jinja`) para que `enable_thinking: false` y `reasoning_effort` funcionen; sin ella, el comportamiento puede desviarse.
- Los datos de rendimiento y calidad provienen del propio autor, sin verificación independiente.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Variante Basalt (MXFP4+MTP+Vision): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-Basalt
- LoRA del modelo: https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA
- Open Game Master (web): https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern (web): https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
- Dataset Epigon Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Plantilla de chat en el repo: https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF/blob/main/chat_template.jinja
