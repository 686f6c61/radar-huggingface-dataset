# ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-DeepSeek-V4.1-Flash-1214-NVFP4-12x32GB-PP3xTP4

## Resumen

V100 Mega Speed Honeypot V-12 es un checkpoint convertido de DeepSeek-V4.1-Flash-1214, un modelo de lenguaje MoE (mixture of experts) de DeepSeek, adaptado por Nick Mermiges (PLI Labs, proprietarylegal.ai) para ejecutarse exclusivamente sobre doce NVIDIA V100-SXM2 de 32 GB repartidas en tres placas NVLink (esquema de paralelismo PP3 x TP4: tres etapas de pipeline por cuatro tarjetas tensor-parallel). El repositorio ocupa 414,8 GB y distribuye los pesos en tres formatos distintos: expertos enrutados en MXFP4/NF4 por archivos binarios, tablas Engram (110,6 GB) y el resto de pesos densos (atención, expertos compartidos, routers, embeddings y head) en un único `dense.gguf` junto a un drafter DSpark para decodificación especulativa.

El objetivo no es ofrecer un checkpoint general, sino acelerar la inferencia de un MoE de gran escala sobre generación Volta (SM70), hardware que los kernels modernos de FP8/NVFP4 y las versiones recientes de vLLM no suelen soportar. El autor advierte explícitamente de que se trata de un layout específico: Transformers, llama.cpp, Ollama, LM Studio y vLLM estándar no pueden cargarlo tal cual, y la torre de visión no está incluida (modelo solo texto).

El interés actual es doble: por un lado, demuestra el tipo de ingeniería necesaria para llevar modelos MoE de frontera a GPUs de datacenter de generación anterior (reparto de expertos por capa y tarjeta, cuantización de escalas MXFP4 con potencias de dos, decodificación especulativa con drafter separado); por otro, sirve como caso de estudio sobre redistribución y cuantización de modelos con licencia MIT, evitando descargar el checkpoint original de 429 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer derivada de DeepSeek-V4.1-Flash-1214 (40 capas con expertos enrutados; capas Engram en capas 1 y 14) |
| Parametros totales | no disponible (el repo no publica el recuento; se refiere a "15.360 expertos enrutados" repartidos en 40 capas, 4 por tarjeta y etapa) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, escala potencia de dos por cada 32), Q8_0, Q5_K, BF16, FP32 para pesos densos; tablas Engram en filas de 144 bytes |
| Idiomas soportados | no disponible (no se declara en la model card) |
| Licencia | MIT |
| Formato de pesos | `experts/L..-r..bin` (160 x 1,80 GB), `dense.gguf`, `engram.bin`, `engram.json`, `drafter/` (safetensors), `base/` (config y tokenizer) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de DeepSeek-V4.1-Flash-1214, un MoE de 40 capas con expertos enrutados (15.360 en total) más expertos compartidos. Sobre esa base, el checkpoint redistribuye los expertos en 160 archivos binarios (`L00-r0-hot.bin` hasta `L39-r3-hot.bin`), cuatro por capa y uno por tarjeta dentro de cada etapa de pipeline: con PP3 y TP4, cada etapa tiene cuatro tarjetas, una por rango (r0 a r3). Los archivos `cold` quedan vacíos porque los expertos residen íntegramente en GPU.

Los pesos densos (atención, propietarios compartidos, routers, embedding y head) se han cuantizado a Q8_0/Q5_K/BF16/FP32 con el cuantizador de llama.cpp en el commit `1acee6bf` y se han empaquetado en `dense.gguf` (7,47 GB). El reparto de tensores y los tipos siguen el layout de `ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF`, aunque ninguno de sus pesos se usa. Las dos tablas Engram ocupan 110,6 GB y se leen durante la generación a través de `engram.bin`, con un hash de 144 bytes por fila. El drafter DSpark (tres shards de safetensors, 7,93 GB) permite decodificación especulativa.

Los expertos provienen de `LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4` en la revisión `cfb4d6fa`: se han reconvertido de escala FP8 cada 16 a escala MXFP4 (potencia de dos) cada 32 sin redondeo. Las tablas Engram de ese pack usan MXFP4 (coseno 0,9934 respecto a la FP8 original de DeepSeek según la model card del propio pack). El config base se copia byte a byte del repositorio oficial de DeepSeek en la revisión `8108c1f4`. No se ha hecho ningún fine-tuning ni entrenamiento adicional.

## Capacidades

- Generación de texto a gran escala con arquitectura MoE (modelo solo texto; la torre de visión está ausente).
- Razonamiento y generación de código heredados del modelo base DeepSeek-V4.1-Flash-1214 (no documentados explícitamente en la ficha).
- Decodificación especulativa mediante el drafter DSpark incluido.
- Esquema de paralelismo PP3 x TP4 optimizado para V100-SXM2 con interconexión NVLink.
- Protocolo de verificación de descarga: `config/model.txt` con tamaños y sumas SHA-256, archivo centinela `complete`.
- Modo de ranking de expertos desactivado por configuración (`even-counts.npz`, tabla de unos), desactivable por el usuario.

No se declaran capacidades de tool calling, agentes, multimodalidad, audio, thinking mode ni número de idiomas soportados.

## Casos de uso

- Investigación sobre quantización de MoE en hardware Volta: el repositorio es un caso práctico de reconversión de NVFP4 a MXFP4 sin redondeo sobre 15.360 expertos, útil para estudiar cómo cambia el layout y qué kernels hacen falta con SM70.
- Evaluación económica de infraestructura: permite comparar coste de doce V100-SXM2 frente a H100 o A100 cuando el modelo ya está cuantizado y el contexto de despliegue requiere una máquina concreta.
- Generación de texto en entornos aislados sin GPUs modernas: si el equipo dispone de un nodo Volta de cuatro placas NVLeng, este checkpoint ofrece una alternativa al despliegue en hardware nuevo.
- Reproducibilidad y auditoría de un release no oficial: el autor publica `SHA256SUMS`, `config/model.txt` y scripts de conversión, lo que permite verificar cada archivo frente a las revisiones `cfb4d6fa` y `8108c1f4` de los modelos base.
- Desarrollo de decodificación especulativa con drafter separado: el drafter DSpark puede reutilizarse para comparar tasas de aceptación frente a otros esquemas sobre un MoE de 40 capas.
- Benchmark de kernels MXFP4 en SM70: el layout de expertos por capa y rango permite probar kernels de MXFP4 en Volta sin tener que re-empaquetar el checkpoint.
- Base para entrenamiento o experimentación posterior sobre modelos DeepSeek: los repositorios de PLI Labs sirven de referencia para distribuir en PP3 x TP4 nuevos checkpoints derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni porcentajes de aceptación del drafter. Tampoco se ofrecen cifras de throughput o latencia.

## Requisitos de hardware

- GPU: 12 x V100-SXM2 de 32 GB obligatorias, repartidas en tres placas NVLink de cuatro tarjetas (PP3 x TP4).
- Sistema operativo: Ubuntu 24.04; también se instalan paquetes listados en `config/apt-packages.txt`.
- Almacenamiento: unos 415 GB de modelo, más espacio para el motor y las conversaciones (el autor recomienda en torno a 450 GB); se recomienda NVMe rápido porque `engram.bin` se lee durante la generación.
- Memoria de sistema: no disponible explícitamente; con 12 x 32 GB de VRAM, la carga de expertos debe caber en GPU (los archivos `cold` están vacíos).
- No cabe en ninguna GPU consumer (ni RTX 4090) ni en configuraciones con menos de doce V100.
- Despliegue: no es compatible con Transformers, llama.cpp, Ollama, LM Studio ni vLLM estándar; requiere el motor y los kernels publicados en el repositorio GitHub de PLI Labs.
- Instalación: `scripts/install.sh` (construye motor, descarga, arranca y ejecuta smoke test) o `scripts/model.sh` para descargar solo el modelo con verificación SHA-256.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Despliegue | Rendimiento |
|---|---|---|---|---|---|---|
| V100-MegaSpeed-Honeypot-V-12 (este) | MoE con 15.360 expertos (total n/d) | n/d | MIT | 12 x V100-SXM2 32 GB | Motor propio en GitHub | n/d |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | n/d (mismo base) | n/d | no declarada en esta ficha | Infraestructura moderna | Transformers, vLLM y afines | n/d |
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 | n/d (mismo base) | n/d | no declarada en esta ficha | H100/B200 (NVFP4) | vLLM/SGLang con soporte NVFP4 | n/d |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | n/d (mismo base) | n/d | no declarada en esta ficha | Mixta (GGUF) | llama.cpp u otros runners GGUF | n/d |

La comparativa real solo puede hacerse por formato y hardware, porque no hay benchmarks publicados para ninguno de los cuatro. Este checkpoint es el único de la lista con licencia MIT explícita y el único empaquetado específicamente para SM70 (V100).

## Limitaciones y advertencias

- Layout no portable: los archivos no cargan en Transformers, llama.cpp, Ollama, LM Studio ni vLLM estándar; el motor se distribuye por separado en GitHub y solo funciona con la máquina y las versiones documentadas.
- Solo texto: la torre de visión no está incluida; no es apta para tareas multimodales.
- Greetings sin system prompt fallan: la model card reporta que, sin prompt de sistema, 17 de 36 saludos cortos produjeron saltos de línea o etiquetas anómalas (pruebas del 2026-12-24), atribuido a los pesos 1214 del modelo base.
- Sin benchmarks: la ausencia de MMLU, HumanEval o mediciones de calidad impide comparar contra DeepSeek-V4.1-Flash-1214 original; el uso queda condicionado a validación propia.
- Tablas Engram con MXFP4 en lugar de FP8: la model card del pack LibertAIDAI reporta coseno 0,9934 frente al original; en este checkpoint se han mantenido esos valores en filas de 144 bytes.
- `dense.gguf` no contiene pesos de los expertos enrutados (solo los referencia); no se puede desplegar sin los archivos `experts/*.bin`.
- Requisitos rígidos de hardware: doce V100-SXM2 de 32 GB, tres placas NVLink, Ubuntu 24.04; cualquier variación invalida el layout.
- Licencia MIT del checkpoint: se aplica al empaquetado; es responsabilidad del usuario revisar la licencia del modelo base DeepSeek y de los packs de origen antes de uso comercial.
- Idiomas y contexto no declarados: no se puede verificar cobertura multilingüe ni longitud efectiva de contexto con la información disponible.
- Coordinación de pipeline paralela sobre hardware antiguo: la latencia efectiva y el throughput no están medidos; no hay garantías de servicio en producción.
- El ranking de expertos está desactivado por defecto (`even-counts.npz`), lo que puede afectar levemente el rendimiento si no se ajusta.
- Se necesita `engram.bin` en NVMe (110,6 GB): sin almacenamiento rápido la generación puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-DeepSeek-V4.1-Flash-1214-NVFP4-12x32GB-PP3xTP4
- Repositorio GitHub de PLI Labs con motor, kernels y scripts: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-DeepSeek-V4.1-Flash-1214-NVFP4-12x32GB-PP3xTP4
- Web del autor: https://proprietarylegal.ai
- Labs del autor: https://proprietarylegal.ai/labs.html
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack NVFP4 de LibertAIDAI (fuente de expertos, Engram y drafter): https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- Layout GGUF de referencia (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Cuantizador de llama.cpp utilizado: https://github.com/ggml-org/llama.cpp
