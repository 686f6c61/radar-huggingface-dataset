# tinyopsec/Solidity-CodeGen-v0.1-GGUF

## Resumen

Solidity-CodeGen-v0.1-GGUF es la distribucion en formato GGUF de credshields/Solidity-CodeGen-v0.1, un ajuste fino sobre Qwen3-4B-Instruct-2507 orientado a la generacion de contratos inteligentes en Solidity con patrones modernos de OpenZeppelin. El modelo base cuenta con 4.022.468.096 parametros, una ventana de contexto de 262.144 tokens y licencia MIT, y esta especializado en producir codigo Solidity (compatible con ^0.8.27 y OpenZeppelin v5) a partir de prompts estructurados.

La relevancia de este repositorio radica en que empaqueta el modelo en cuantizaciones GGUF de 2 a 16 bits (entre 1,67 GB y 8,05 GB), lo que permite ejecutarlo localmente con llama.cpp, llama-cpp-python, LM Studio u Ollama en GPUs de consumo, sin necesidad de infraestructura de servidor. Es un caso de uso muy acotado al desarrollo Web3 y a la auditoria asistida de contratos, donde la reproducibilidad y el despliegue local son criticos por la sensibilidad del codigo generado.

El repositorio fue creado y actualizado el 27 de diciembre de 2026, no registra descargas ni likes, y esta etiquetado para conversacion y generacion de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, ajuste fino de Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF en 16, 8, 6, 5, 4, 3 y 2 bits (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |

Detalle de las cuantizaciones publicadas en el repositorio:

| Archivo | Bits | Tamano | Uso recomendado |
|---|---|---|---|
| `model_q4_k_m.gguf` (primera fila, 16 bits) | 16 | 8,05 GB | Referencia a precision completa |
| `model_q8_0.gguf` | 8 | 4,28 GB | Casi sin perdida |
| `model_q6_k.gguf` | 6 | 3,31 GB | Alta calidad |
| `model_q5_k_m.gguf` | 5 | 2,89 GB | Alta calidad, compacto |
| `model_q4_k_m.gguf` | 4 | 2,50 GB | Equilibrado, recomendado |
| `model_q3_k_m.gguf` | 3 | 2,08 GB | Huella reducida |
| `model_q2_k.gguf` | 2 | 1,67 GB | Tamano minimo |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 de 4 mil millones de parametros en configuracion densa (no Mixture-of-Experts), derivada de Qwen/Qwen3-4B-Instruct-2507 mediante ajuste fino supervisado por credshields para tareas de generacion de Solidity. La model card del repositorio GGUF no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos corresponden al modelo base original y no estan disponibles en la informacion proporcionada.

La innovacion practica de esta publicacion es la conversion a GGUF con un espectro amplio de cuantizaciones (desde Q2_K hasta 16 bits), lo que permite ajustar el equilibrio entre fidelidad numerica y huella de memoria segun el hardware. La model card recomienda prompts estructurados con restricciones explicitas (version de Solidity, imports permitidos, nombre de contrato, simbolo, features y constraints) y temperatura 0 para generacion de codigo, ademas de combinar el modelo con el servidor MCP local de OpenZeppelin Contracts para mejorar la exactitud de las importaciones.

## Capacidades

- Generacion de codigo Solidity para contratos inteligentes con patrones OpenZeppelin v5 (por ejemplo, ERC20 con Ownable y funciones de mint restringidas).
- Seguimiento de prompts estructurados con restricciones explicitas de version, imports, constructor y features.
- Generacion conversacional de codigo en un unico bloque de codigo, segun el formato de prompt recomendado.
- Ventana de contexto de 262.144 tokens, adecuada para contratos extensos y contextos de repositorio.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el formato conversacional de llama.cpp.
- Generacion determinista con temperatura 0, orientada a reproducibilidad en tareas de codigo.
- No dispone de capacidades de vision, audio, tool calling ni agentes documentadas en la informacion disponible.

## Casos de uso

- Generacion de tokens ERC20 con OpenZeppelin v5: el modelo produce contratos con nombre, simbolo, constructor con `initialOwner`, `Ownable` y funciones `mint` restringidas a `onlyOwner` a partir de un prompt estructurado con version ^0.8.27.
- Prototipado rapido de contratos durante el desarrollo Web3: permite iterar plantillas base localmente con temperatura 0 y revisar el resultado antes de pasar a auditoria formal.
- Integracion en pipelines de revision de codigo: el modelo puede ejecutarse con llama-cpp-python dentro de scripts de CI para generar borradores de contratos a partir de especificaciones de producto.
- Asistencia en entornos sin conexion: al caber en GPU de consumo con Q4_K_M (2,50 GB), se puede desplegar en estaciones de trabajo de desarrollo sin exponer el codigo a servicios en la nube.
- Estandarizacion de plantillas de contratos en equipos: la combinacion de prompt estructurado y temperatura 0 genera salidas reproducibles utiles para documentar convenciones internas.
- Educacion y formacion en Solidity: el modelo sirve como generador de ejemplos comentables sobre ERC20, Ownable y restricciones de acceso, siempre sujeto a revision y auditoria posterior.
- Despliegue local via Ollama o LM Studio: se puede crear un modelo Ollama con `PARAMETER temperature 0` y consumirlo desde herramientas de desarrollo con interfaz grafica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de Solidity.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,05 GB en 16 bits, 4,28 GB en Q8_0, 3,31 GB en Q6_K, 2,89 GB en Q5_K_M, 2,50 GB en Q4_K_M, 2,08 GB en Q3_K_M y 1,67 GB en Q2_K (solo pesos; anadir memoria para el KV cache segun la longitud de contexto usada).
- La cuantizacion Q4_K_M (recomendada por el autor) cabe en GPUs de consumo con 4 GB o mas de VRAM; las variantes Q2_K y Q3_K_M caben en GPUs de 2 a 3 GB.
- GPU recomendadas: el repositorio no especifica GPUs objetivo. Por tamano, cualquier GPU consumer de 4 a 8 GB (por ejemplo, RTX 3060, RTX 4060, RTX 4070) puede ejecutar Q4_K_M; GPUs de datacenter como A100 o H100 permiten precision completa y contextos largos, pero no son necesarias para el uso previsto.
- Opciones de despliegue documentadas: llama.cpp (`llama-cli -m model_q4_k_m.gguf --temp 0`), llama-cpp-python (`Llama(model_path=..., n_ctx=8192)`), LM Studio y Ollama (via Modelfile con `PARAMETER temperature 0`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tinyopsec/Solidity-CodeGen-v0.1-GGUF | 4,02 B | 262.144 | MIT | GGUF (2-16 bits) | Especializado en Solidity, derivado de Qwen3-4B |
| credshields/Solidity-CodeGen-v0.1 | No disponible en la informacion | 262.144 (segun model card del GGUF) | MIT | No disponible | Modelo base original sin cuantizar |
| Qwen/Qwen3-4B-Instruct-2507 | 4 B (familia Qwen3) | No disponible | No disponible | No disponible | Modelo base sin ajuste para Solidity |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- El modelo esta ajustado para generacion de codigo Solidity; no se documentan capacidades generales fuera de ese dominio y su utilidad en otras tareas no esta evaluada.
- Riesgo de alucinacion en APIs, imports y funciones de OpenZeppelin: la model card advierte explicitamente de revisar y auditar siempre los contratos generados.
- Solo soporta ingles como idioma documentado; los prompts en otros idiomas no tienen garantia de calidad.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre el codigo generado y su seguridad recae en el usuario; no hay garantia de correccion ni de ausencia de vulnerabilidades.
- La model card recomienda usar temperatura 0 y prompts estructurados; fuera de esas condiciones la calidad de salida puede degradarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validacion comunitaria publica.
- La informacion sobre datos de entrenamiento, composicion del dataset y metodo de ajuste no esta disponible, lo que limita la evaluacion de sesgos y de cobertura.
- La fila de cuantizacion a 16 bits del repositorio aparece etiquetada con el nombre `model_q4_k_m.gguf`, lo que puede generar confusion al seleccionar el archivo; conviene verificar el tamano (8,05 GB) frente a la variante Q4_K_M real (2,50 GB).

## Enlaces

- Repositorio GGUF: https://huggingface.co/tinyopsec/Solidity-CodeGen-v0.1-GGUF
- Modelo base ajustado: https://huggingface.co/credshields/Solidity-CodeGen-v0.1
- Modelo Qwen3 base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
