# valereseach/vela-sd-turbo-int-v2

## Resumen

Vela PoI v2 es un artefacto de inferencia derivado de stabilityai/sd-turbo, publicado por valereseach dentro del ecosistema Vela Core, una blockchain de Proof-of-Inference. No es un modelo de difusion nuevo: es sd-turbo (codificador de texto CLIP ViT-H mas U-Net, un unico paso Euler en t = 999, resolucion 512x512) redefinido como un programa entero bit-exacto. Los pesos se cuantizan a int8 por canal de salida, las activaciones usan potencias de dos dinamicas de 16 bits y las no linealidades (SiLU, GELU, softmax, ruido gaussiano) se implementan mediante tablas de busqueda.

El objetivo del modelo es el consenso determinista entre nodos: cualquier nodo Vela (implementacion en C++ con AVX2) y el minero CUDA producen salidas identicas byte a byte para la misma semilla. Los nodos rechazan cualquier fichero cuyo hash de modelo no coincida con el esperado, lo que convierte la reproducibilidad en un requisito de protocolo y no en una buena practica opcional.

La relevancia practica es acotada pero clara: sirve como referencia para verificar inferencia en entornos distribuidos y como ejemplo de exportacion determinista de un modelo de difusion float a un formato entero verificable. La calidad declarada es de 30,5 dB de PSNR medio frente a sd-turbo en float con ruido identico, es decir, una degradacion medible pero contenida. El repositorio ocupa 2,4 GB y el fichero de pesos `sd-turbo-int.poisd` pesa 1,19 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (U-Net) con codificador de texto CLIP ViT-H, derivada de sd-turbo; formulacion entera bit-exacta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; sin ventana de contexto declarada) |
| Tipos de cuantizacion | int8 en pesos (per output channel), activaciones de 16 bits en potencias de dos dinamicas, tablas de busqueda para SiLU/GELU/softmax/ruido |
| Idiomas soportados | no disponible (heredados del tokenizer CLIP de sd-turbo) |
| Licencia | Stability AI Community License (license_name: stabilityai-ai-community) |
| Formato de pesos | `.poisd` (contenedor propietario Vela); tambien disponible en formato VIR en `valereseach/vela-sd-turbo-int-v2-vir` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de sd-turbo: un U-Net de difusion latente con codificador de texto CLIP ViT-H, configurado para generacion en un unico paso (Euler en t = 999) a 512x512. Sobre esa base, el autor redefine el grafo completo como un programa entero: pesos int8 por canal de salida, activaciones de 16 bits con escala potencia de dos dinamica, GroupNorm y LayerNorm enteros, y sustitucion de SiLU, GELU, softmax y muestreo gaussiano por tablas de busqueda precalculadas.

No hay entrenamiento adicional ni ajuste fino: el fichero se genera de forma determinista a partir de los pesos fp16 publicos de sd-turbo mediante el exportador `contrib/poi-sd/sdint.py` del repositorio Vela, que actua como especificacion ejecutable. La salida del modelo es un latente x0 de 4x64x64 en int16 (Q8), 32768 bytes, que debe decodificarse con el VAE de sd-turbo. La innovacion tecnica central es la determinacion bit-exacta: las implementaciones en C++ (AVX2) y CUDA producen bytes identicos, lo que habilita verificacion criptografica de la inferencia.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 en un unico paso de difusion.
- Salida determinista y byte-identica entre CPU (AVX2) y GPU (CUDA), requisito para consenso.
- Produccion de latentes x0 en int16 (Q8) decodificables con el VAE de sd-turbo.
- Verificacion de integridad mediante SHA-256 del fichero y hash de modelo `TaggedHash("POI/model")`.
- Exportacion reproducible desde los pesos fp16 publicos de sd-turbo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta vision ni audio de entrada; solo texto como prompt.
- Capacidades multilingues no documentadas; dependen del tokenizer CLIP heredado.

## Casos de uso

- Verificacion de inferencia en blockchain: el modelo actua como unidad de trabajo consensuada en Vela Core; los nodos validan el hash del fichero y comparan la salida latente byte a byte antes de aceptar el resultado de un minero.
- Mineria de Proof-of-Inference: `sd_miner.py` ejecuta el modelo contra el nodo RPC y produce latentes verificables; la naturaleza determinista elimina la necesidad de tolerancia numerica entre maquinas.
- Auditoria de reproducibilidad: investigadores pueden regenerar el fichero desde sd-turbo con `sdint.py` y comprobar que el SHA-256 coincide, validando la cadena de custodia del artefacto.
- Generacion de imagenes de baja latencia en produccion: al requerir un solo paso de difusion y pesos int8 de 1,19 GB, es adecuado para entornos con restricciones de memoria donde no se necesita maxima fidelidad.
- Referencia para cuantizacion determinista: sirve como caso de estudio para exportar otros modelos de difusion a formatos enteros verificables con PSNR controlado.
- Pruebas de conformidad de implementaciones: desarrolladores de nodos o mineros pueden usar el par de hashes publicados para validar que su implementacion reproduce exactamente las salidas esperadas.
- Prototipado de pipelines texto-a-imagen con decodificacion VAE externa: el latente Q8 de 32768 bytes puede alimentar un VAE separado en flujos donde se quiera desacoplar la parte costosa.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PSNR medio frente a sd-turbo en float (imagenes decodificadas, ruido identico) | 30,5 dB |
| Pasos de difusion | 1 (Euler en t = 999) |
| Resolucion de salida | 512x512 |
| Tamano del fichero de pesos | 1,19 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo texto-a-imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa 1,19 GB en int8, por lo que la huella de pesos es inferior a 1,5 GB antes de activaciones y VAE.
- GPU recomendadas: no especificadas por el autor; el minero oficial es CUDA y los nodos validan en C++ con AVX2, por lo que se asume soporte en GPU NVIDIA y CPU x86-64 con AVX2.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de pesos, aunque no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: `velad` (nodo Vela) con `-poimodel=sd-turbo-int.poisd` y `contrib/poi-sd/sd_miner.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Determinismo |
|---|---|---|---|---|---|
| Vela PoI v2 (este modelo) | no disponible | no aplica | `.poisd` int8 / VIR | Stability AI Community | Bit-exacto entre CPU y CUDA |
| stabilityai/sd-turbo | no disponible | no aplica | safetensors fp16 | Stability AI Community | No garantizado |
| Modelos de difusion cuantizados convencionales (p. ej. int8 via diffusers) | no disponible | no aplica | safetensors int8 | Segun modelo base | No garantizado |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de otros artefactos con garantia de determinismo bit-exacto en la informacion proporcionada.

## Limitaciones y advertencias

- La calidad se degrada respecto a sd-turbo en float: 30,5 dB de PSNR medio implica diferencias visibles en imagenes decodificadas.
- El formato `.poisd` es propietario y solo lo consumen nodos Vela; no es interoperable con ecosistemas estandar de difusion.
- Los nodos rechazan cualquier fichero con hash de modelo distinto, lo que impide sustituir pesos o modificar el grafo sin romper el consenso.
- La licencia Stability AI Community permite uso comercial solo tras registro con Stability AI y limitado a entidades con ingresos anuales inferiores a 1 millon de USD; es imprescindible revisar `LICENSE.md` antes de cualquier despliegue productivo.
- No hay informacion sobre sesgos del modelo; hereda los del dataset de entrenamiento de sd-turbo.
- Riesgo de alucinacion visual y de prompts mal interpretados, comun en modelos de difusion de un solo paso.
- Idiomas soportados no documentados; el rendimiento multilingue depende del tokenizer CLIP y no esta evaluado.
- Al ser un derivado cuantizado, no debe tratarse como sustituto de sd-turbo cuando se requiera maxima fidelidad.
- El modelo no es un LLM: no soporta razonamiento, codigo, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/valereseach/vela-sd-turbo-int-v2
- Variante en formato VIR: https://huggingface.co/valereseach/vela-sd-turbo-int-v2-vir
- Modelo base: https://huggingface.co/stabilityai/sd-turbo
- Sitio de Vela Research: https://velaresearch.ai
- Repositorio fuente de Vela Core: https://git.velaresearch.ai/velaresearch/vela
