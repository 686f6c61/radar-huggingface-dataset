# xThr45hx/Bonsai-27B-Tensor_G6

## Resumen

Bonsai-27B-Tensor_G6 es un paquete de programas NPU compilados que permiten ejecutar el modelo Bonsai-27B de PrismML (cuantizado a 1 bit) sobre la NPU del Google Tensor G6, el SoC que equipa el Pixel 11. No se trata de un modelo nuevo entrenado desde cero, sino de una re-codificacion de los pesos de Bonsai-27B en formato de programas ejecutables por la NPU, generada por el usuario xThr45hx mediante el motor `bonsai_npu` del runtime Tensor G6 NPU. El objetivo es claro: llevar un modelo de 27.000 millones de parametros a inferencia completamente en dispositivo (on-device) en un telefono, con todas las multiplicaciones de matrices ejecutandose en la NPU.

El modelo subyacente, Bonsai-27B, es una variante 1-bit de Qwen3.6-27B (Alibaba Cloud, Apache-2.0) con arquitectura hibrida: 48 capas DeltaNet y 16 capas de atencion. PrismML lo distribuye en formato GGUF (Q1_0 para pesos principales y Q4_1 para el drafter DSpark de decodificacion especulativa). Este repositorio concreto contiene 69 programas NPU mas 65 variantes T=4 que comparten pesos, con un total de 3.758 MB de pesos a aproximadamente 1,17 bits por peso (parametros de 1 bit con escalas fp16 y compresion Huffman).

La relevancia es doble: por un lado demuestra que es viable ejecutar un modelo de 27B en un movil con generacion de aproximadamente 10 tokens por segundo y un consumo de 0,49 julios por token de prompt; por otro, ilustra el ecosistema emergente de compilacion de modelos para NPUs de consumo, un area tradicionalmente cerrada y dominada por toolchains propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer: 48 capas DeltaNet + 16 capas de atencion (base Qwen3.6-27B) |
| Parametros totales | 27.000 millones (modelo base Bonsai-27B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (se menciona atencion KV int4 con "context buckets") |
| Tipos de cuantizacion | 1 bit (Q1_0) para pesos principales; Q4_1 para el drafter DSpark; escalas fp16; compresion Huffman |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y licencia de PrismML); los programas NPU compilados no estan cubiertos por la licencia MIT del runtime |
| Formato de pesos | Programas NPU compilados (`.bin`) + GGUF Q1_0 y Q4_1 para tensores del lado CPU |

## Arquitectura y entrenamiento

El modelo base Bonsai-27B deriva de Qwen3.6-27B y conserva su arquitectura hibrida: 48 capas DeltaNet (una variante de atencion lineal con estado recurrente) combinadas con 16 capas de atencion clasica. PrismML lo cuantiza a 1 bit con escalas fp16, lo que reduce el peso a 3.758 MB tras compresion Huffman de los parametros. Incluye un drafter DSpark (Q4_1) para decodificacion especulativa, con programas NPU separados para su trunk, contexto y modulos Markov.

Este repositorio no entrena nada: re-codifica los pesos de Bonsai-27B en 69 programas NPU (mas 65 variantes T=4 que comparten pesos) mediante el SDK Tensor de Google. Los programas cubren capas fusionadas DeltaNet + MLP + proyeccion de entrada, capas de atencion, cuatro partes de LM-head, atencion KV int4 por buckets de contexto, programas de estado DeltaNet y los programas del drafter DSpark. El motor `bonsai_npu` selecciona el modo mas rapido comprobando la presencia de archivos `t4_p0.bin` en cada directorio de capa. No se dispone de informacion sobre el dataset de entrenamiento original de Bonsai-27B ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa (drafter DSpark, tasa de aceptacion del 48 % en la prueba del 2026-12-08).
- Razonamiento y respuesta a prompts largos: se valido con un prompt de 5.462 tokens tipo "needle" con respuesta correcta.
- Coincidencia de logits con llama.cpp en CPU (coseno ≥ 0,99997, texto greedy identico), lo que indica fidelidad numerica de la implementacion NPU.
- Ejecucion completamente on-device: todas las multiplicaciones de matrices en la NPU del Tensor G6, con el proceso consumiendo 0,13 nucleos de CPU.
- Soporte de modo chat (`--chat`) en el motor `bonsai_npu`.
- Capacidades multilingues: no disponible.
- Tool calling, function calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en Pixel 11: el modelo corre integramente en la NPU con aproximadamente 5,1 GB de dma-buf y 7 GB de RAM libre, lo que permite un chatbot privado sin conexion ni envio de datos a la nube.
- Procesamiento de documentos largos en el dispositivo: con un prompt de 5.462 tokens validado y prefill de 13,3 tok/s, es adecuado para resumir o consultar documentos extensos localmente.
- Autocompletado y generacion de texto en aplicaciones moviles: la generacion de aproximadamente 10 tok/s con drafting especulativo hace viable la escritura asistida en tiempo real.
- Investigacion en eficiencia energetica: el consumo medido de 0,49 J por token de prompt y 0,13 nucleos de CPU lo convierten en una plataforma de referencia para estudiar inferencia de bajo consumo en movil.
- Desarrollo y validacion de runtimes NPU: sirve como caso de prueba para el motor `bonsai_npu` y para comparar fidelidad numerica frente a llama.cpp en CPU.
- Escenarios de privacidad estricta: al no requerir red, encaja en aplicaciones sanitarias, legales o financieras donde los datos no pueden salir del dispositivo.
- Prototipado de decodificacion especulativa en hardware movil: el drafter DSpark y sus programas NPU permiten experimentar con tecnicas de aceleracion en un SoC de consumo.

## Benchmarks y rendimiento

| Metrica | Valor (Pixel 11 Pro XL) |
|---|---|
| Fidelidad de logits vs llama.cpp CPU | Coseno ≥ 0,99997, texto greedy identico |
| Prompt needle de 5.462 tokens | Respuesta correcta |
| Prefill | 13,3 tok/s |
| Generacion con drafting especulativo | ~10 tok/s |
| Consumo por token de prompt | 0,49 J |
| Uso de CPU del proceso | 0,13 nucleos |
| Tiempo de carga (check 2026-12-08) | 5,4 s |
| Prompt de 26 tokens | 13,1 tok/s |
| Generacion de 40 tokens | 7,1 tok/s con drafts DSpark (48 % aceptados) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Dispositivo objetivo: Pixel 11 con SoC Google Tensor G6 (NPU Tensor G6). No es ejecutable en otro hardware sin recompilar los programas.
- Memoria: el motor reserva aproximadamente 5,1 GB de dma-buf; se recomienda iniciarlo con al menos 7 GB de RAM disponible.
- Pesos: 3.758 MB en los programas NPU, mas el GGUF Q1_0 (vocabulario, embeddings y tensores del lado CPU) y opcionalmente el drafter DSpark Q4_1.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable; este repositorio no esta pensado para GPU de escritorio.
- Despliegue: exclusivamente mediante el motor `bonsai_npu` del runtime Tensor G6 NPU (repositorio GitHub `xThr45hx-npu/pixel-tensor-npu`, directorio `models/bonsai27`), compilado con `build.sh` y ejecutado como root con `LD_LIBRARY_PATH=/system/lib64:/vendor/lib64`.
- Latencia y throughput: prefill 13,3 tok/s y generacion ~10 tok/s con drafting en Pixel 11 Pro XL; 7,1 tok/s en la prueba de 40 tokens.
- Cuantizacion en movil: 1 bit con escalas fp16 y compresion Huffman, lo que permite que 27B quepan en un telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Bonsai-27B-Tensor_G6 (este) | 27B (1 bit) | no disponible | NPU Tensor G6 (Pixel 11) | Apache-2.0 (pesos); programas no cubiertos por MIT | 10 tok/s en movil, 0,49 J/token de prompt |
| prism-ml/Bonsai-27B-gguf | 27B (1 bit) | no disponible | CPU/GPU via llama.cpp (GGUF) | Apache-2.0 | Modelo base; misma fidelidad numerica de referencia |
| Qwen3.6-27B (Alibaba Cloud) | 27B | no disponible | GPU/CPU en fp16/bf16 | Apache-2.0 | Modelo original sin cuantizar; no cabe en movil |
| Alternativas 1-bit on-device de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- Acoplamiento total al hardware: los programas solo se ejecutan en la NPU del Tensor G6 (Pixel 11); no hay portabilidad a otros SoC sin recompilar con el SDK Tensor de Google.
- Requiere ejecucion como root y acceso al runtime `bonsai_npu`; no es un paquete listo para produccion general.
- Los programas NPU compilados no estan cubiertos por la licencia MIT del runtime; revisar `NOTICE.txt` y la licencia de PrismML antes de redistribuir.
- La cuantizacion a 1 bit puede degradar la calidad respecto al modelo Qwen3.6-27B original; no se han publicado evaluaciones de calidad (MMLU, HumanEval) en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue equilibrado.
- Consumo de memoria elevado para un movil: ~5,1 GB de dma-buf y ~7 GB de RAM libre, lo que puede limitar la multitarea.
- Repositorio con muy poca traccion (9 descargas, 0 likes) y creado en diciembre de 2026; no hay garantia de mantenimiento ni soporte.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xThr45hx/Bonsai-27B-Tensor_G6
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- Runtime Tensor G6 NPU (GitHub): https://github.com/xThr45hx-npu/pixel-tensor-npu
