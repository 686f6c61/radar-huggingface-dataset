# taurusduan/Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4

## Resumen

Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4 es una recuantizacion en precision mixta NVFP4 del text encoder sin censura (abliterated) para el generador de video MiniMax-H3. Lo publica el usuario taurusduan a partir del trabajo previo de ethanfel, que a su vez parte de Qwen3-VL-32B de Alibaba y de la adaptacion de MiniMaxAI para su pipeline de generacion de video. No es un modelo de proposito general: es un componente de inferencia que traduce prompts de texto (y potencialmente imagen) en el condicionamiento que consume el modelo de difusion de MiniMax-H3.

El problema que resuelve es de despliegue: la version INT8-ConvRot del encoder Heretic ocupa 26,4 GB y no cabe en tarjetas de 16 GB sin offload a RAM del sistema. Esta build reduce el peso a 15,7 GB, exactamente el mismo tamano que el encoder NVFP4 oficial de Comfy-Org, por lo que actua como sustituto directo en flujos de ComfyUI: basta con apuntar el nodo `CLIPLoader` a este fichero. La diferencia frente al oficial es que conserva el trabajo de "abliteration" (eliminacion de rechazos y sesgos de alineamiento) del linaje Heretic.

La relevancia es acotada pero concreta: permite ejecutar generacion de video MiniMax-H3 con un encoder de 32B sin censura en una sola GPU consumer de 16 GB, con un pico de VRAM medido de aproximadamente 9,9 GB durante la generacion. La licencia declarada es Apache 2.0, aunque los pesos de MiniMax-H3 subyacentes quedan sujetos a la MiniMax H3 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-VL-32B adaptado como text encoder de MiniMax-H3), cuantizacion mixta NVFP4/INT8 |
| Parametros totales | 32B (heredados de Qwen3-VL-32B; no se detalla el recuento exacto en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (350 capas lineales, `TensorCoreNVFP4Layout`, group size 16) + INT8 para `model.embed_tokens` (151936 x 5120 = 778 M parametros) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (pesos MiniMax-H3 sujetos a MiniMax H3 Community License) |
| Formato de pesos | safetensors (`qwen3vl_32b_heretic_minimax_h3_nvfp4.safetensors`, 15,7 GB) |

## Arquitectura y entrenamiento

El modelo es un text encoder basado en Qwen3-VL-32B, adaptado por MiniMaxAI para su pipeline de generacion de video MiniMax-H3 y posteriormente modificado por ethanfel mediante tecnicas de abliteration para eliminar el comportamiento de rechazo. Sobre esa base, esta build aplica una recuantizacion de INT8-ConvRot a NVFP4 en precision mixta: 350 capas lineales se almacenan en NVFP4 con group size 16, mientras que la capa de embeddings (`model.embed_tokens`, 778 M parametros) se mantiene en INT8, replicando la decision de Comfy-Org en su build oficial NVFP4 para evitar OOM durante el proceso de cuantizacion en GPUs de 16 GB.

La innovacion tecnica destacable no esta en el entrenamiento (no se aportan datos sobre tokens, composicion del dataset ni etapas de RLHF/DPO) sino en el procedimiento de recuantizacion. Los pesos upstream estan "rotados" mediante ConvRot: cada peso se almacena como `W_stored = W @ H^T`, donde H es una matriz de Hadamard normalizada por grupos de 256 columnas, y las activaciones se rotan en tiempo de ejecucion para compensar. Recuantizar directamente sin deshacer esa rotacion produce un fichero que carga y ejecuta sin errores pero genera condicionamiento sin sentido (el autor documenta un caso en el que un prompt de una calle en guerra produjo un barco rapido en aguas abiertas). La correccion consiste en multiplicar por H de nuevo antes de recuantizar, aprovechando la ortogonalidad de la matriz. El proceso de "bake" completo se ejecuta en una sola GPU de 16 GB en unos dos minutos.

## Capacidades

- Codificacion de texto e imagen a condicionamiento para el pipeline de generacion de video MiniMax-H3 (rol de text encoder, no de modelo generativo autonomo).
- Generacion de video con audio a partir de prompts de texto, integrada en flujos de ComfyUI mediante el nodo `CLIPLoader` con tipo `minimax`.
- Capacidades heredadas de Qwen3-VL-32B: comprension de lenguaje natural y vision-lenguaje (no se detallan en la model card mas alla de la arquitectura base).
- Comportamiento "uncensored"/abliterated: sin rechazos ante prompts creativos o sensibles, objetivo declarado del linaje Heretic.
- Compatibilidad directa con el ecosistema ComfyUI y con los metadatos `comfy_quant` por capa, que permiten cargar el fichero mixto NVFP4/INT8 sin manejo especial.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de video vertical para redes sociales en hardware consumer: con 9,9 GB de pico de VRAM medidos en una RTX PRO 2000 Blackwell de 16 GB, un creador individual puede producir clips de 6 s a 480x864 con audio sin alquilar GPUs de 80 GB.
- Sustitucion directa en flujos ComfyUI existentes: al tener el mismo tamano (15,7 GB) que el encoder NVFP4 oficial de Comfy-Org, se cambia la ruta en `CLIPLoader` y el resto del grafo (modelo de difusion `fl2va` pruned INT8, VAEs, sampler `res_multistep` a 20 pasos) permanece intacto.
- Prototipado creativo sin restricciones de alineamiento: el caracter abliterated permite explorar prompts que los encoders censurados rechazan o suavizan, util en preproduccion audiovisual y experimentacion artistica.
- Investigacion sobre cuantizacion de modelos grandes: el repositorio documenta el fallo de rotacion ConvRot y el script de correccion, lo que lo convierte en material de referencia para quien recuantice otros encoders con el mismo esquema.
- Despliegue en estaciones de trabajo con una sola GPU: el uso de RAM del sistema medido (~36 GB para el proceso ComfyUI) es asumible en workstations convencionales, lo que permite montar un puesto de generacion de video local sin infraestructura de datacenter.
- Evaluacion comparativa de calidad de cuantizacion: el autor verifico equivalencia visual frente a la build INT8-ConvRot upstream con el mismo prompt y semilla, lo que sirve como caso de estudio de hasta donde degrada NVFP4 la fidelidad del condicionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas de calidad de video cuantificadas). La unica medicion aportada es operativa:

| Metrica | Valor |
|---|---|
| GPU de prueba | 1x RTX PRO 2000 Blackwell (16 GB, sm_120) |
| Pico de VRAM durante generacion | ~9,9 GB |
| Encoder cargado en VRAM | 14,9 GB (carga dinamica) |
| RAM del sistema usada por ComfyUI | ~36 GB |
| Salida de prueba | 6 s, 480x864 vertical, con audio, `res_multistep` 20 pasos, Sage Attention, ComfyUI 0.30.0 |
| Tiempo de bake (recuantizacion) | ~2 minutos en una GPU de 16 GB |

## Requisitos de hardware

- VRAM para inferencia: ~9,9 GB de pico en el escenario medido; el encoder necesita 14,9 GB si se mantiene completamente en VRAM.
- GPU recomendadas: RTX PRO 2000 Blackwell (16 GB, sm_120) validada por el autor; cualquier GPU Blackwell con soporte nativo de NVFP4. Las arquitecturas anteriores no tienen soporte de hardware para NVFP4.
- Cabe en GPU consumer: si, en tarjetas de 16 GB con soporte NVFP4 (la build existe precisamente para ese segmento); no cabe en GPUs de 8-12 GB.
- Opciones de despliegue: ComfyUI 0.30.0 o superior con el nodo `CLIPLoader` (tipo `minimax`); requiere ademas el modelo de difusion y los VAEs de Comfy-Org/MiniMax-H3. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un componente de ComfyUI.
- Latencia y throughput: no disponibles; solo se documenta el pico de VRAM y el tiempo de bake.

## Comparativa con modelos similares

| Modelo | Tamano | Cabe en 16 GB | Censura | Licencia | Notas |
|---|---|---|---|---|---|
| Heretic NVFP4 (este repo) | 15,7 GB | Si | No (abliterated) | apache-2.0 | Recuantizado desde INT8-ConvRot |
| Heretic INT8-ConvRot (upstream, ethanfel) | 26,4 GB | No (requiere offload) | No (abliterated) | apache-2.0 | Build de referencia con mayor fidelidad teorica |
| Comfy-Org NVFP4 (oficial) | 15,7 GB | Si | Si | segun Comfy-Org / MiniMax H3 Community License | Mismo tamano, sin abliteration |

No se dispone de datos de benchmarks para comparar calidad entre estas tres builds; la unica comparacion cualitativa es la del autor, que afirma equivalencia visual entre esta build y la INT8-ConvRot upstream con prompt y semilla identicos.

## Limitaciones y advertencias

- Solo funciona en hardware con soporte NVFP4 (Blackwell, sm_120); en GPUs anteriores el fichero no es utilizable.
- Hereda el redondeo de la cuantizacion INT8 intermedia: el autor senala que un bake directo desde BF16 seria marginalmente mas limpio, pero no disponia de esos pesos.
- Riesgo de fallo silencioso en recuantizaciones: si se manipulan los pesos sin deshacer la rotacion ConvRot, el modelo carga y ejecuta pero produce condicionamiento sin relacion con el prompt, sin lanzar errores. Cualquier derivado debe verificar este punto.
- El caracter abliterated elimina los mecanismos de rechazo, lo que implica ausencia de salvaguardas ante contenido sensible; no es adecuado para aplicaciones con requisitos de moderacion.
- Licencia mixta: el repositorio declara Apache 2.0, pero los pesos de MiniMax-H3 subyacentes estan sujetos a la MiniMax H3 Community License, con posibles restricciones de uso comercial que deben revisarse antes de produccion.
- No es un modelo de proposito general: no debe usarse para chat, codigo o razonamiento autonomo; su unica funcion es la codificacion de condicionamiento para MiniMax-H3.
- Sin datos publicados sobre sesgos, idiomas soportados, longitud de contexto efectiva ni tasas de alucinacion en el rol de encoder.
- Repositorio sin descargas ni likes en el momento de la consulta y creado en noviembre de 2026: no hay validacion independiente de la comunidad.
- El consumo de ~36 GB de RAM del sistema debe tenerse en cuenta al planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taurusduan/Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4
- Modelo base (INT8-ConvRot): https://huggingface.co/ethanfel/Qwen3-VL-32B-Ultra-Heretic-MiniMax-H3-ComfyUI-INT8-ConvRot
- MiniMax-H3 (MiniMaxAI): https://huggingface.co/MiniMaxAI/MiniMax-H3
- Componentes oficiales de Comfy-Org para MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Perfil del autor de la recuantizacion (Lna-Lab): https://x.com/Tono_Ken3
