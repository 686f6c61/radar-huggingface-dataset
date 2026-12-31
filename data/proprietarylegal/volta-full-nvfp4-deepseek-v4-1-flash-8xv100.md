# ProprietaryLegal/Volta-Full-NVFP4-DeepSeek-V4.1-Flash-8xV100

## Resumen

Volta-Full-NVFP4-DeepSeek-V4.1-Flash-8xV100 es un paquete de despliegue y no un modelo de pesos independiente: contiene el motor parcheado (vLLM con modificaciones propias), el conversor, la configuracion, las pruebas y la documentacion necesarios para servir DeepSeek-V4.1-Flash-1017 sobre ocho tarjetas NVIDIA V100-SXM2 de 32 GB. Lo publica Nick Mermiges (PLI Labs) bajo el identificador ProprietaryLegal y con licencia Apache 2.0. El modelo base es un transformer MoE de DeepSeek en su variante Flash del linaje V4.1, con 40 capas y 384 expertos enrutados por capa segun los datos que menciona la model card.

El objetivo tecnico es ejecutar todos los expertos enrutados con los valores exactos del empaquetado NVFP4 de NVIDIA (`nvidia/DeepSeek-V4.1-Flash-1017-NVFP4`, 429,0 GB) en hardware Volta (SM70), que no dispone de unidades nativas FP4. El conjunto completo de expertos convertidos ocupa 299,5 GB y supera la memoria agregada de las ocho tarjetas (256 GB), por lo que el motor mantiene en GPU los expertos mas usados segun un histograma propio y lee el resto desde la memoria del host durante el decodificado, lo que el autor identifica como el principal coste de esta compilacion.

La relevancia de la ficha es limitada pero informativa: es una build archivada el 25 de noviembre de 2026, marcada como sustituida por `ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4`. La model card advierte de que la pagina no aloja pesos y de que una instalacion limpia desde los ficheros publicos nunca se verifico. Se conserva como referencia de un flujo de cuantizacion NVFP4 sobre Volta y de las mediciones publicadas (83,8 % en 513 preguntas de MMLU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos enrutados por capa segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y MXFP4 en expertos enrutados; GGUF IQ2_XXS e IQ4_NL en el resto de pesos; paquetes "packs" convertidos a NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 ficheros), GGUF Engram IQ4_NL, paquetes de expertos en formato propio del motor (derivados de NVFP4), safetensors del modelo base |

## Arquitectura y entrenamiento

El modelo base, `deepseek-ai/DeepSeek-V4.1-Flash-1017`, es un transformer con mezcla de expertos cuya capa MoE reparte cada token entre 384 expertos por capa a lo largo de 40 capas. El repositorio no documenta el numero total de parametros, los activos por token, la composicion del dataset de entrenamiento, el numero de tokens ni las fases de alineamiento (RLHF, DPO u otras). Tampoco describe innovaciones de arquitectura del modelo base; todas las modificaciones son de inferencia.

Las innovaciones descritas pertenecen al stack de servicio. Por un lado, un conversor (`harness/benchmarks/nvfp4_8r/build_packs.py`) transforma los expertos de NVIDIA NVFP4 en paquetes legibles por el motor; el autor verifica la conversion comparando 44.696.862.720 valores, todos iguales a los de NVIDIA, y contrasta byte a byte 12 registros contra su conversor. Por otro, un planificador de residencia de expertos guiado por un histograma de uso (`engine/private/p16-tally.npz` con forma [phases, 40 layers, 384 experts]) decide que expertos permanecen en VRAM y cuales se leen de host (unos 101 GB de memoria libre). El despliegue usa paralelismo pipeline x tensor PP2xTP4, dos placas NVLink de cuatro V100-SXM2 32 GB, y decodificacion especulativa con un drafter `dspark` de 7,9 GB (ficheros 44, 45 y 46 del base). El motor de partida es 1Cat-vLLM con parches propios, sobre el que se aplican dos ficheros nuevos y tres parches.

## Capacidades

- Generacion de texto autoregresiva en pipeline `text-generation` (unica tarea declarada en los metadatos del repositorio).
- Razonamiento y escritura: la unica metrica publicada es MMLU con el modelo servido, sin desglose por tarea.
- Decodificacion especulativa con drafter `dspark` de 7,9 GB, que acelera el decodificado en teoria aunque no se publica el factor de aceleracion conseguido.
- Servicio por lotes y en produccion mediante vLLM parcheado, con paralelismo PP2xTP4 distribuido en dos nodos de cuatro GPU.
- Ejecucion con expertos en memoria del host (offload), lo que permite servir un modelo mayor que la VRAM agregada a cambio de latencia adicional.
- No se documentan capacidades de vision, audio, tool calling, function calling, agentes o modo de razonamiento con etiquetas think.

## Casos de uso

- Servicio de inferencia sobre hardware Volta heredado: permite explotar ocho V100-SXM2 de 32 GB en dos nodos con NVLink para servir un MoE de gran tamano sin migrar a Ampere o Hopper, a costa de leer del host los expertos menos frecuentes.
- Investigacion sobre formatos FP4 en SM70: el repositorio incluye el conversor, las pruebas de igualdad de valores y las mediciones, de modo que sirve como banco de pruebas para evaluar NVFP4 y MXFP4 sobre hardware sin unidades nativas.
- Evaluacion de estrategias de residencia de expertos: el planificador basado en histogramas [phases, 40 layers, 384 experts] es un caso realista para estudiar politicas de caching de expertos en MeO con memoria limitada.
- Despliegue de decodificacion especulativa con drafter externo: la integracion de `dspark` (7,9 GB) sobre un MoE cuantizado permite medir el efecto del borrador en un escenario de dos nodos PP2xTP4.
- Replicacion de comparativas de cuantizacion: las mediciones MMLU (83,8 % sobre 513 preguntas, intervalo del 95 % de 80,7 a 86,7 %) son un punto de referencia para comparar NVFP4 frente a EXL3 u otras cuantizaciones del mismo modelo base.
- Conservacion de artefactos y trazabilidad de recetas de ingenieria: como build archivada con ficheros fuente identificados por revision (`ad1e8991`, `1bae0e10`, `480550d3`), documenta una receta reproducible de empaquetado de expertos, aunque con la limitacion de que una de las revisiones fue retirada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto de medicion |
|---|---|---|
| MMLU (513 preguntas) | 83,8 % correctas (intervalo del 95 %: 80,7-86,7 %) | 2026-11-11, 1,475 MHz; 38 preguntas sin respuesta contadas como incorrectas |
| Igualdad numerica de expertos | 44.696.862.720 valores comparados con los de NVIDIA, todos iguales | Conversion NVFP4 verificada; 12 registros en 4 rangos comprobados byte a byte |
| Comparativa con modelos similares | No se han publicado resultados de benchmarks comparativos en la informacion disponible. | |

No se publican datos de HumanEval, GSM8K, contexto largo ni throughput/latencia.

## Requisitos de hardware

- VRAM: 8 x V100-SXM2 de 32 GB (256 GB en total), repartidas en dos placas NVLink de cuatro GPU con paralelismo PP2xTP4.
- Memoria del host: aproximadamente 101 GB libres para los expertos que no caben en VRAM, leidos durante el decodificado.
- Almacenamiento del despliegue: 138,2 GB (GGUF del modelo), 110,6 GB (Engram IQ4_NL), 299,5 GB (paquetes de expertos generados) y 7,9 GB (drafter), mas 14 MB de configuracion base. El paquete Volta Max uPLIft con los expertos ya convertidos ocupa 556 GB.
- GPU recomendadas: exclusivamente V100/SM70, que es el objetivo de la build; no se indican alternativas en Ampere, Hopper ni RTX.
- Cabeza en GPU consumer: no disponible; el requisito de 8 x 32 GB en un interconnect NVLink descarta tarjetas consumer excepto mediante configuraciones muy particulares no documentadas.
- Opciones de despliegue: vLLM modificado (1Cat-vLLM con parches propios) y una configuracion especifica en `engine/`; no se documentan Ollama, llama.cpp ni TGI.
- Latencia y throughput: no disponibles; el autor solo senala que la lectura de expertos desde host es el principal coste de esta compilacion. No hay factor de aceleracion de la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Volta-Full-NVFP4-DeepSeek-V4.1-Flash-8xV100 | no disponible | no disponible | MMLU 83,8 % (513 preguntas) | Apache 2.0 | Archivado; la card indica que no puede ejecutarse desde este repositorio por si solo |
| V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4 (reemplazo) | no disponible | no disponible | no disponible | no disponible en la informacion | Declarado como sustituto oficial |
| Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-hot_iq-8xV100-SXM2-PP2xTP4 | no disponible | no disponible | no disponible | no disponible en la informacion | Paquete de 556 GB con los ficheros fuente necesarios |
| nvidia/DeepSeek-V4.1-Flash-1017-NVFP4 | no disponible | no disponible | no disponible | no disponible en la informacion | 429,0 GB, fuente de los expertos |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF (revision `ad1e8991`) | no disponible | no disponible | no disponible | no disponible en la informacion | Revision retirada el 27-12-2026; sustituta con otro particionado |

## Limitaciones y advertencias

- La model card indica que la pagina no contiene pesos; solo incluye codigo, configuracion, pruebas, documentacion y una herramienta de enlace. La ejecucion requiere descargar por separado los GGUF, el fichero Engram, el modelo base y los paquetes de expertos.
- El autor declara que "una instalacion limpia desde estos ficheros publicos nunca se verifico" y que la comprobacion de 2026-12-25 no concluyo en un arranque real sobre las tarjetas.
- La build esta marcada como sustituida por V-8 y se conserva solo como registro; la revision `ad1e8991` de ISTA-DASLab fue retirada del Hub el 27 de diciembre de 2026, por lo que la receta original no es reproducible tal cual y obliga a usar los ficheros de otro paquete.
- Requiere que el usuario aporte su propio histograma de uso de expertos (`p16-tally.npz` con `phases`, que debe incluir una denominada `teacher`). Sin el, el planificador de residencia no puede funcionar.
- El rendimiento depende del trafico: el histograma decide que expertos son "calientes"; un cambio de distribucion de uso puede forzar mas lectura desde host y degradar la latencia de forma dificil de predecir.
- Exposicion a alucinacion y sesgos: no hay evaluaciones de seguridad, sesgo ni toxicidad en la informacion disponible; la unica cifra de calidad es MMLU sobre 513 preguntas, con 38 sin respuesta contadas como erroneas.
- No se documentan idiomas soportados ni longitud de contexto; la ventana de contexto no puede darse por buena para casos de uso de contexto largo.
- Licencia Apache 2.0 declarada en los metadatos y en la cabecera de la model card, pero el modelo base, el paquete de NVIDIA y los GGUF de terceros tienen sus propias condiciones, no verificadas en esta informacion; conviene revisarlas antes de un uso comercial.
- Cualquier dato de parametros, parametros activos y contexto debe consultarse en la card de `deepseek-ai/DeepSeek-V4.1-Flash-1017`; en este repositorio no consta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-Full-NVFP4-DeepSeek-V4.1-Flash-8xV100
- Repositorio GitHub del proyecto: https://github.com/ProprietaryLegal/Volta-Full-NVFP4-DeepSeek-V4.1-Flash-8xV100
- Paquete Volta Max uPLIft (556 GB, ficheros fuente y expertos convertidos): https://huggingface.co/ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-hot_iq-8xV100-SXM2-PP2xTP4/tree/d274dc970fc408245be5d3db51c74003583f8cbb
- Build sustituta: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/tree/1bae0e1088993b9b82de08f59de5be5a34e42170
- Expertos NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4/tree/480550d349ede47a048eb65a276c5c01a06256e2
- GGUF de ISTA-DASLab (revision retirada): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Mediciones del autor: docs/measurements.md (en el repositorio GitHub)
- Documento de instalacion: RUNNING.md (en el repositorio GitHub)
- Sitio del autor: https://proprietarylegal.ai/labs.html y https://proprietarylegal.ai
