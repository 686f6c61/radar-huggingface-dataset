# Xylolabs/Phi-4-mini-reasoning-DEEPX

## Resumen

Phi-4-mini-reasoning-DEEPX es un paquete de grafos DXNN cuantizados a 8 bits del modelo microsoft/Phi-4-mini-reasoning, preparado por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El modelo subyacente es un transformer de la familia Phi-4 mini, afinado específicamente para razonamiento matemático y problemas de lógica de varios pasos, y en este paquete se despliega con 115 grafos que permanecen residentes en 3,60 GiB de DRAM de la NPU.

La relevancia de esta variante radica en que traslada un modelo de razonamiento a un acelerador de borde con memoria muy limitada: la NPU ejecuta la parte pesada (las proyecciones de las capas) mientras la CPU host calcula embeddings, normalizaciones, atención, muestreo y, en las capas 1 y 3, las 8 mayores entradas de las proyecciones `down` de cada token. El resultado es una decodificación de 9,8 tokens por segundo (102,4 ms por token) con un primer token de 11,1 s para un prompt de 128 tokens, medido en una tarjeta DX-M1 M.2.

El paquete ocupa 6,7 GB de descarga, de los cuales 2,9 GB corresponden al contexto host (`pack/`). Se distribuye bajo licencia MIT heredada de Microsoft, aunque su uso práctico está condicionado al hardware DX-M1 y al runtime propietario de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-4 mini) cuantizado a 8 bits con grafos DXNN; ejecución híbrida NPU DX-M1 + CPU host |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 128K tokens en el modelo base; el ejemplo de ejecución usa `--ctx 2176` (máximo real del runtime no disponible) |
| Tipos de cuantizacion | 8 bits (grafos DXNN de 8 bits) |
| Idiomas soportados | no disponible (la model card reporta fallos en coreano, con respuestas en chino o mixtas incluso en FP32) |
| Licencia | MIT (heredada de microsoft/Phi-4-mini-reasoning) |
| Formato de pesos | Grafos DXNN (`graphs/`) + paquete host (`pack/` con tokenizer y pesos complementarios); runtime dx-open-runtime, librería `dxrt` |

## Arquitectura y entrenamiento

El componente base, microsoft/Phi-4-mini-reasoning, es un transformer de la familia Phi-4 mini entrenado con datos sintéticos de alta densidad de razonamiento y posteriormente afinado para tareas matemáticas y de lógica en múltiples pasos. El contexto declarado del modelo base es de 128K tokens. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos deben consultarse en el informe técnico de Microsoft.

Sobre esa base, Xylolabs ha generado 115 grafos DXNN de 8 bits para la NPU DEEPX DX-M1, correspondientes al commit `0e3b1e2d02ee` del modelo original. El reparto de trabajo es híbrido: la NPU ejecuta los grafos y la CPU host se encarga de embeddings, normalizaciones (RMSNorm y similares), atención, muestreo y, en las capas 1 y 3, de las 8 mayores entradas de la proyección `down` de cada token. Los 115 grafos residen simultáneamente en 3,60 GiB de DRAM de la NPU, con un tiempo de carga de 2,3 s. Una revisión del 24 de diciembre de 2026 reduce la divergencia KL de WikiText-2 de 0,2174 a 0,0513 a cambio de aumentar el coste de decodificación de 91,2 a 102,4 ms por token y de empeorar el tiempo hasta el primer token.

## Capacidades

- Generación de texto con razonamiento explícito: la card del modelo base indica un modo de razonamiento (etiquetas think) activable o desactivable.
- Resolución de problemas matemáticos de varios pasos: problemas de enunciado, demostraciones formales, cálculo simbólico y razonamiento lógico estructurado.
- Seguimiento de contexto largo en el modelo base (128K tokens), limitado en la práctica por la configuración del runtime (`--ctx 2176` en el ejemplo oficial).
- Ejecución en borde sobre NPU DX-M1 con latencia acotada y consumo reducido frente a GPU.
- Interfaz de línea de comandos (`dx_open_llm`) más scripts de instalación y flujo automatizable para agentes de programación.
- Capacidad multilingüe limitada: el modelo base maneja inglés y otros idiomas, pero la propia medición del paquete reporta que las preguntas en coreano producen respuestas en chino o en idioma mixto, también en FP32.
- Tool calling, function calling y soporte de agentes: no disponible en la información proporcionada para esta variante.

## Casos de uso

- Tutoría de matemáticas en dispositivos sin GPU: el modelo puede descomponer un problema de enunciado en pasos, comprobar la solución intermedia y ofrecer la derivación, con 9,8 tok/s en una NPU DX-M1 que consume una fracción de la energía de una GPU.
- Verificación de cuentas en entornos industriales de borde: integrado en un PLC o una pasarela que recibe lecturas de sensores y aplica comprobaciones aritméticas y lógicas, aprovechando que los 115 grafos caben en 3,60 GiB y no requieren conexión a la nube.
- Asistente de depuración de fórmulas en hojas de cálculo: el modelo explica y corrige expresiones matemáticas o de agregación paso a paso en un equipo con CPU AVX2/FMA y NPU DX-M1.
- Generación de demostraciones y símbolos en flujos de educación o investigación: el modelo base está entrenado para demostraciones formales y cálculo simbólico, y el paquete permite desplegarlo en puestos de trabajo sin GPU.
- Preprocesado offline de conjuntos de problemas matemáticos: ejecutando el modelo en modo batch sobre la NPU para generar soluciones candidatas o etiquetas de razonamiento en un corpus interno, con el matiz de que el throughput es bajo (9,8 tok/s por tarjeta).
- Evaluación de calidad de cuantización en pipelines de compresión: el KL de 0,0513 en WikiText-2 y el 90,1 % de top-1 permiten usar este paquete como referencia al comparar otras técnicas de cuantización sobre Phi-4-mini-reasoning.
- Prototipado en una tarjeta de borde para un asistente de voz local: la latencia de primer token de 11,1 s con 128 tokens de prompt obliga a restringir el prompt; es más apto para consultas cortas y sin streaming que para diálogo continuo.

## Benchmarks y rendimiento

Mediciones publicadas por Xylolabs para DX-M1 M.2 con dx-open-runtime v0.5.0:

| Metrica | Valor |
|---|---:|
| Decodificacion | 9,8 tok/s (102,4 ms/tok) |
| Primer token, prompt de 128 tokens | 11,1 s |
| WikiText-2, KL / top-1 (4.088 filas) | 0,0513 / 90,1 % |
| Chat, KL / top-1 (373 filas) | 0,1061 / 92,8 % |
| Verificacion de respuestas, thinking activado (7 items, EN/KO) | 4/7 (FP32: 3/7, sin perdidas) |
| Memoria NPU | 3,60 GiB (115 grafos, carga en 2,3 s) |
| Descarga | 6,7 GB, de ellos 2,9 GB para el host (`pack/`) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion proporcionada para esta variante cuantizada. La model card también señala de forma explícita que el KL de este paquete es más alto que el de otros paquetes de 8 bits de Xylolabs porque las salidas afiladas del modelo amplifican el error de cuantización.

## Requisitos de hardware

- Memoria en NPU: 3,60 GiB de DRAM ocupados por los 115 grafos, más espacio de trabajo para tokenización y muestreo en el host. El autor advierte de que una tarjeta de 4 GiB no tiene margen para un segundo modelo.
- Disco: 6,7 GB de descarga, de los que 2,9 GB son `pack/` (host) y el resto, grafos.
- CPU host: Ubuntu 26.04 x86-64 con instrucciones AVX2/FMA, `dxm1-open` y `curl`. El ejemplo oficial usa `--threads 6`.
- Acelerador: NPU DEEPX DX-M1 (probado en formato M.2). No se ha publicado compatibilidad con GPU NVIDIA, AMD ni Apple Silicon.
- Modelos consumer GPU: no aplica; el paquete depende de la NPU DX-M1. Para ejecutar el modelo base sin NPU habría que usar la versión safetensors o GGUF de Microsoft u otros proveedores.
- Despliegue: runtime dx-open-runtime v0.7.4 (instalación vía script `install.sh` con `--prebuilt`), `uv` 0.14.0 para descarga con `huggingface-hub` y CLI `dx_open_llm` con los parámetros `--pack`, `--graphs`, `--ids`, `--ctx 2176`, `--max-new 768`, `--fast`, `--fast-math`, `--threads 6`, `--spin-us 2000`.
- Latencia y throughput: 102,4 ms por token en decodificación (9,8 tok/s) y 11,1 s hasta el primer token con un prompt de 128 tokens. La carga de los grafos añade 2,3 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-DEEPX (este) | no disponible (base mini) | 128K en el base; `--ctx 2176` en el ejemplo | 9,8 tok/s en DX-M1; KL 0,0513 en WikiText-2 | MIT | Hugging Face, requiere NPU DX-M1 |
| microsoft/Phi-4-mini-reasoning | no disponible en la información disponible | 128K tokens | no disponible (referencia FP32 en la card: 3/7 en verificación de respuestas con thinking) | MIT | Hugging Face, pesos originales |
| Phi-4-mini-instruct | no disponible en la información disponible | no disponible | no disponible | MIT | Hugging Face, variantes ONNX |
| Phi-4-reasoning | mayor que la familia mini (cifra no disponible) | no disponible | no disponible | MIT | Hugging Face |

La comparación directa con alternativas cuantizadas para NPU de borde (por ejemplo, paquetes para otros aceleradores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo entrenado y validado solo para razonamiento matemático: Microsoft indica explícitamente que no está diseñado ni evaluado en todos los propósitos posteriores.
- Divergencia de cuantización: el KL de 0,0513 en WikiText-2 y 0,1061 en chat es más alto que en otros paquetes de 8 bits del mismo autor, porque las distribuciones de salida afiladas del modelo amplifican el error. En un test de 7 ítems de verificación de respuestas solo se aciertan 4 con thinking activado (3 en FP32).
- Idiomas: la card reporta que las preguntas en coreano obtienen respuestas en chino o en idioma mixto, incluso con el modelo en FP32. La lista completa de idiomas soportados no está disponible.
- Contexto efectivo: aunque el modelo base admite 128K, el flujo de ejemplo limita `--ctx` a 2176, con `--max-new 768`. No se documenta el máximo real del runtime.
- Hardware restringido: depende de la NPU DEEPX DX-M1 y de la CPU host para embeddings, normas, atención y muestreo. No es un paquete portable a GPU ni a CPU sola.
- Coste de primer token elevado: 11,1 s para 128 tokens de prompt penaliza el diálogo interactivo y los agentes con prompts largos.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de terceros.
- Riesgo de alucinación: es un riesgo general de los modelos de razonamiento y no se han publicado tasas de alucinación específicas para esta variante.
- Licencia MIT: permite uso comercial, pero el runtime y las herramientas de Xylolabs pueden tener condiciones propias que no se detallan en la información proporcionada.
- Versión de artefactos: los archivos se reemplazaron el 24 de diciembre de 2026 (KL de 0,2174 a 0,0513, decodificación de 91,2 a 102,4 ms). Si se descargó antes de esa fecha, hay que volver a bajar los archivos a una carpeta vacía.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-DEEPX
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning/tree/0e3b1e2d02ee478a3743abe3f629e9c0cb722e0a
- Informe técnico (paper): https://huggingface.co/papers/2504.21233
- Informe técnico de Microsoft: https://aka.ms/phi4-mini-reasoning/techreport
- Blog de Phi-4-mini-reasoning: https://aka.ms/phi4-mini-reasoning/blog
- Artículo para desarrolladores: https://techcommunity.microsoft.com/blog/azuredevcommunityblog/make-phi-4-mini-reasoning-more-powerful-with-industry-reasoning-on-edge-devices/4409764
- Phi Cookbook: https://github.com/microsoft/PhiCookBook
- Portal Phi: https://azure.microsoft.com/en-us/products/phi
- Prueba en Azure: https://aka.ms/phi4-mini-reasoning/azure
- Guía del modelo en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-deepx/
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalación: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Documentación de benchmarks del paquete: `BENCHMARKS.md` en el repositorio de Hugging Face
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
