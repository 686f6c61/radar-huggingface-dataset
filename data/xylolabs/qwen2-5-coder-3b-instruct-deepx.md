# Xylolabs/Qwen2.5-Coder-3B-Instruct-DEEPX

## Resumen
Qwen2.5-Coder-3B-Instruct-DEEPX es una conversion cuantizada a 8 bits del modelo Qwen/Qwen2.5-Coder-3B-Instruct, publicada por Xylolabs como un paquete de grafos DXNN completos para la NPU DEEPX DX-M1. El objetivo es ejecutar un LLM de codigo de 3.090 millones de parametros completamente residente en la memoria de la NPU (2,90 GiB de DRAM) sin intercambio de bancos, orientado a inferencia en el borde y en tarjetas M.2 de bajo consumo.

El modelo base es el 3B instruction-tuned de la familia Qwen2.5-Coder, un transformer causal con RoPE, SwiGLU, RMSNorm, atencion con sesgo QKV y embeddings atados, 36 capas y atencion con GQA (16 cabezas Q, 2 KV). La conversion DEEPX no cambia la arquitectura, sino el formato de ejecucion: 56 grafos (qkv de la primera capa, 36 bloques transformer fusionados y 19 fragmentos de LM-head) que se cargan con `dx_open_llm` del runtime dx-open-runtime.

Su relevancia es acotada pero concreta: permite desplegar un asistente de codigo con contexto de hasta 32.768 tokens en una NPU dedicada, con ~11,1 tokens/s de decodificacion y una divergencia de 0,0248 de KL frente a PyTorch FP32 en WikiText-2. Es un artefacto de nicho, con licencia Qwen Research License, util para integradores de hardware DEEPX mas que para despliegues GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados; 36 capas; GQA (16 cabezas Q, 2 KV) |
| Parametros totales | 3,09 mil millones (2,77 mil millones sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; en el paquete DEEPX el ejemplo de ejecucion usa `--ctx 512` |
| Tipos de cuantizacion | 8 bits completos (grafos DXNN); KV cache soportado en FP32 e int8; solo se distribuye la variante 8-bit |
| Idiomas soportados | No disponible (la model card del base no lista idiomas; la verificacion de respuestas se hizo en EN/KO) |
| Licencia | Qwen Research License (campo `license: other`, `license_name: qwen-research`) |
| Formato de pesos | Grafos DXNN propietarios (carpeta `graphs`), tokenizer `pack/tokenizer.json`, libreria `dxrt`; no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer causal denso de 36 bloques con atencion por consultas agrupadas (GQA) de 16 cabezas para Q y 2 para KV, que es lo que reduce el coste de memoria del cache KV. El entrenamiento del base se realizo en dos fases (pretraining y post-training) sobre 5,5 billones de tokens que incluyen codigo fuente, datos de text-code grounding y datos sinteticos, segun la documentacion de la familia Qwen2.5-Coder. No se detalla en la informacion disponible la composicion exacta del dataset ni si el post-training uso RLHF, DPO u otra tecnica.

La aportacion especifica de esta release es la compilacion/quantizacion a 8 bits sobre hardware DEEPX: el paquete contiene 56 grafos (`l00_qkv`, 36 bloques fusionados y 19 fragmentos de LM-head) que se mantienen residentes en 2,90 GiB de DRAM de la NPU, con un tiempo de carga de 1,87-1,92 s. El repositorio ocupa 3,7 GB. Las etiquetas del repo marcan el proyecto Xylolabs como comunidad independiente, no afiliada a DEEPX Co., Ltd. Se citan los articulos arXiv 2409.12186 (Qwen2.5-Coder) y 2407.10671 (Qwen2) como referencias del modelo base.

## Capacidades
- Generacion de texto y codigo: entrenado explicitamente en generacion de codigo, razonamiento sobre codigo y correccion de codigo.
- Instrucciones en formato chat: es la variante instruct, por lo que acepta prompts conversacionales.
- Razonamiento matematico y competencias generales heredadas del Qwen2.5 base.
- Contexto largo: hasta 32.768 tokens en el modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: la familia se presenta como base para code agents, pero no hay benchmarks ni documentacion especifica para este paquete cuantizado.
- Capacidades multilingues: no disponibles en la informacion (verificacion de respuestas en EN/KO a nivel experimental).
- Capacidades especiales: solo texto; sin vision ni audio. La ejecucion se limite a traves del binario `dx_open_llm` sobre NPU DX-M1.

## Casos de uso
- Asistente de codigo en dispositivo de borde: integrar el paquete en una caja o solucion embarcada con tarjeta DX-M1 M.2 para autocompletar y explicar codigo sin conexion, con ~11 tokens/s y 2,90 GiB de huella de NPU.
- Revision de codigo en preproduccion: usar los grafos fusilados para generar sugerencias de correccion sobre fragmentos de hasta cientos de lineas, con el prompt y el codigo enviados como IDs de token desde `pack/tokenizer.json`.
- Generacion de fragmentos de codigo en entornos air-gapped: al no depender de GPU CUDA ni de descargas en tiempo de ejecucion, encaja en entornos con restricciones de red donde el paquete DXNN se instala en disco.
- Chat de soporte tecnico con contexto acotado: con `--ctx 512` de ejemplo y prompts de 128 tokens se puede atender conversaciones cortas de historial tecnico, controlando la ventana para mantener la latencia en ~90 ms por token.
- Evaluacion de hardware DEEPX para POC: como referencia de consumo y rendimiento en pruebas de laboratorio (Ryzen 5 9600X como host, PCIe 3.0 x4, 58-61 C de temperatura en placa enfriada).
- Canalizacion de prompt a token IDs en Linux: el flujo usa `tokenizers<1` en Python y el binario Rust `dx_open_llm` v0.5.0, por lo que es util en pipelines automatizados de generacion por lotes.
- Prototipado de code agents en el borde: sirve como modelo auxiliar para agentes de eleccion de herramientas y reescritura de comandos, siempre que el usuario acepte la ausencia de soporte documentado de tool calling en esta conversion.

## Benchmarks y rendimiento
Datos publicados por el autor en la model card (DX-M1 M.2, PCIe 3.0 x4, Ryzen 5 9600X, `dx_open_llm` v0.5.0, prompt de 128 tokens de WikiText-2 y 128 tokens greedy, mediana de 3 ejecuciones con la placa fria):

| Metrica | Valor |
|---|---:|
| Decode (`--fast --spin-us 2000`, KV FP32) | 11,10 tok/s (90,1 ms/tok) |
| Decode (`--async-reap`, identico bit a bit vs KV FP32) | 11,21 tok/s (89,2 ms/tok) |
| Decode (`--kv-dtype int8`) | 11,29 tok/s (88,6 ms/tok) |
| Huella en NPU | 2,90 GiB (56 grafos, carga de 1,87-1,92 s) |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0248 / 92,1 % |
| Chat KL / top-1 (435 filas) | 0,0124 / 98,2 % |
| Verificacion real de respuestas (33 items, EN/KO) | 27/33 (FP32: 26/33) |

La precision se mide frente a PyTorch FP32. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este paquete en la informacion disponible.

## Requisitos de hardware
- VRAM/NPU DRAM: 2,90 GiB residentes en la NPU DX-M1 para los 56 grafos; el repo completo ocupa 3,7 GB en disco.
- GPU: no aplica; el artefacto no esta pensado para CUDA ni ROCm. No se puede cargar con vLLM, llama.cpp, Ollama ni TGI al no distribuirse en safetensors ni GGUF.
- Tipo de acelerador: tarjeta DEEPX DX-M1 en formato M.2, conectada por PCIe 3.0 x4.
- Host de referencia: CPU x86-64 con Ryzen 5 9600X y Linux; el runtime se compila con Cargo (Rust) y usa el driver `dxm1-open`.
- Despliegue: `dx_open_llm` de dx-open-runtime v0.5.0, con el tokenizer de `pack/tokenizer.json` (requiere `tokenizers<1` en Python). La ejecucion se realiza pasando IDs de token en un fichero de una linea.
- Latencia y throughput: ~90 ms por token y 11,1-11,3 tokens/s en decodificacion; carga de 1,87-1,92 s; temperatura de placa de 58-61 C.
- No cabe en GPU de consumo porque el formato y el runtime son especificos de NPU, aunque el modelo base de 3B si cabria en una GPU de 8-16 GB si existiera una version estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-3B-Instruct-DEEPX | 3,09 B | 32.768 (base); 512 en ejemplo | Grafos DXNN para NPU DX-M1 | Qwen Research License | 11,10 tok/s; KL 0,0248 en WikiText-2 |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3,09 B | 32.768 | Safetensors, transformers | Qwen Research License | No disponible en esta informacion |
| Qwen2.5-Coder-7B-Instruct | 7 B (familia) | No disponible | Safetensors | Qwen Research License | No disponible en esta informacion |
| Qwen2.5-Coder-0.5B / 1.5B | 0,5 / 1,5 B (familia) | No disponible | Safetensors | Qwen Research License | No disponible en esta informacion |

La comparativa directa solo es significativa frente al modelo base: esta release anade el formato DXNN y la ejecucion en NPU, pero hereda las mismas limitaciones de licencia y no publica los benchmarks de codigo del base.

## Limitaciones y advertencias
- Licencia Qwen Research License: restringe el uso comercial; hay que revisar `LICENSE` y `NOTICE` antes de desplegar en producto.
- El paquete solo es ejecutable con `dx_open_llm` v0.5.0 y el driver `dxm1-open` en Linux; no funciona con runners estandar de otra plataforma.
- La model card no documenta composicion de datos de entrenamiento ni uso de RLHF/DPO; el riesgo de sesgo no esta caracterizado.
- Riesgo de alucinacion inherente al base de 3B, especialmente en contextos largos y en codigo de APIs poco frecuentes; la verificacion bit a bit frente a FP32 no elimina este riesgo.
- Idiomas oficiales no declarados; las pruebas de respuesta se hicieron en ingles y coreano (27/33), lo que no garantiza calidad en espanol.
- El ejemplo de ejecucion usa `--ctx 512`, muy inferior a los 32.768 tokens del base; el rendimiento con ventanas largas no esta medido en la informacion disponible.
- La precision KL de 0,0248 en WikiText-2 y 0,0124 en chat son medidas frente a FP32, no indicadores de calidad funcional del modelo.
- Proyecto de comunidad independiente, sin afiliacion ni respaldo de DEEPX Co., Ltd.
- Sin descargas ni likes en el momento de la consulta (0/0), por lo que no hay evidencia externa de validacion independiente.
- El flujo de prompt requiere convertir texto a IDs de token externamente; no hay servidor HTTP ni API estandar incluidos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/tree/488639f1ff808d1d3d0ba301aef8c11461451ec5
- dx-open-runtime (GitHub): https://github.com/XylolabsInc/dx-open-runtime
- dxm1-open driver (GitHub): https://github.com/XylolabsInc/dx-open-driver
- Proyecto tensix-bfp-gptq (GitHub): https://github.com/XylolabsInc/tensix-bfp-gptq
- Articulo arXiv 2409.12186 (Qwen2.5-Coder): https://arxiv.org/abs/2409.12186
- Articulo arXiv 2407.10671 (Qwen2): https://arxiv.org/abs/2407.10671
- Blog de la familia Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder-family/
- Repositorio Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
