# yuri1921/Sovereign-Qwen3-4B-Hybrid-v3

## Resumen

Sovereign-Qwen3-4B-Hybrid-v3 es un contenedor de un solo fichero en formato AGIX v3 publicado por el usuario yuri1921, que empaqueta directamente un GGUF Q4_K_M de Qwen3-4B-Instruct (modelo base Qwen/Qwen3-4B, licencia Apache-2.0) para su uso en la aplicacion Android Nexus Architect mediante llama.rn. No se trata de un modelo entrenado desde cero ni de un fine-tune nuevo: el bloque de pesos es byte a byte identico al GGUF de origen, y el empaquetado no incorpora ningun entrenamiento adicional.

El contenedor ocupa 2.497.286.144 bytes (aproximadamente 2,33 GiB) e incluye la plantilla de chat oficial en formato ChatML, lo que permite a llama.rn formatear correctamente los turnos de sistema, usuario y asistente. El objetivo declarado es la inferencia en dispositivo (on-device) en telefonos Android, con un formato de contenedor propietario de pagina de 4096 bytes y cabecera con el nombre Sovereign-Qwen3-4B-Instruct-v3.

Su relevancia es limitada y de nicho: el repositorio registra 0 descargas y 1 like en el momento de la consulta, y el propio modelo base Qwen3-4B esta disponible publicamente en GGUF con licencia Apache-2.0. Cualquier evaluacion tecnica del rendimiento debe remitirse a las capacidades de Qwen3-4B en cuantizacion Q4_K_M, no a mejoras atribuibles a este empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (modelo base Qwen/Qwen3-4B); no se detalla en la informacion disponible |
| Parametros totales | 4B (segun el modelo base Qwen3-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF) incluido en el contenedor AGIX v3 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF dentro de contenedor propietario AGIX v3; el fichero `sovereign_qwen3_4b_instruct_v3.agix` contiene un bloque GGUF de 2.497.280.256 bytes |

## Arquitectura y entrenamiento

El contenedor AGIX v3 se compone de tres bloques: el Bloque 1 contiene el GGUF Qwen3-4B Q4_K_M (2.497.280.256 bytes, a partir de `yuri1921/Qwen3-4B-Instruct-GGUF` → `Qwen3-4B-Q4_K_M.gguf`, cuyo origen aguas arriba es Qwen/Qwen3-4B-GGUF), y los Bloques 2 y 3 estan vacios (0 bytes cada uno). La cabecera usa el magic `AGIX`, version 3, paginas de 4096 bytes y el nombre `Sovereign-Qwen3-4B-Instruct-v3`.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO en la informacion disponible, porque el autor declara explicitamente que no se entrena nada durante el empaquetado y que el Bloque 1 es identico byte a byte al GGUF de origen. No se menciona ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. La unica aportacion del repositorio es el formato de contenedor y la inclusion de la plantilla de chat oficial ChatML.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla ChatML oficial de Qwen3, soportada por llama.rn.
- Razonamiento y codigo inherentes al modelo base Qwen3-4B (no se detallan capacidades especificas en la informacion disponible).
- Ejecucion en dispositivo (on-device) en Android a traves de la aplicacion Nexus Architect y llama.rn.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados en la model card).
- Modo thinking (etiquetas think de Qwen3): la model card no menciona su uso ni configuracion concreta; no disponible.

## Casos de uso

- Inferencia local en Android con Nexus Architect: el contenedor esta disenado para que la app extraiga el Bloque 1 y lo ejecute con llama.rn, permitiendo conversacion con un LLM de 4B cuantizado a Q4_K_M sin conexion ni servidores externos.
- Prototipado de asistentes moviles sin conectividad: al ser un unico fichero de ~2,33 GiB con plantilla ChatML, permite distribuir un asistente de chat completo junto con la aplicacion.
- Demostraciones de formatos de contenedor propietarios (AGIX v3): su estructura de bloques y cabecera de 4096 bytes sirve como referencia para experimentar con empaquetado de pesos.
- Evaluacion comparativa de Qwen3-4B en cuantizacion Q4_K_M: al ser el peso identico al GGUF de origen, permite medir el rendimiento de Q4_K_M en moviles y compararlo con otras cuantizaciones del mismo modelo.
- Integracion en pipelines offline de analisis de texto en dispositivo: util en escenarios donde los datos no pueden salir del telefono y se acepta la calidad de un 4B cuantizado a 4 bits.
- Base para pruebas de extraccion y verificacion de integridad: el repositorio publica SHA-256 del contenedor y del GGUF de origen, lo que facilita validar el proceso de desempaquetado en pipelines de QA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el bloque GGUF Q4_K_M ocupa 2.497.280.256 bytes (~2,33 GiB), por lo que se requiere al menos ~2,5-3 GB de memoria libre para pesos y overhead de contexto y KV cache; estimacion orientativa, no publicada en la informacion disponible.
- GPU recomendadas: no disponible; el destino declarado es Android con llama.rn, no GPU de servidor.
- Cabe en GPU de consumo: si, por tamano (Q4_K_M de 4B), en tarjetas con 4 GB o mas de VRAM; no se proporcionan pruebas de rendimiento.
- Opciones de despliegue: llama.rn en Android (Nexus Architect); al ser el Bloque 1 un GGUF estandar, tambien seria compatible con llama.cpp y Ollama tras extraerlo, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sovereign-Qwen3-4B-Hybrid-v3 (este) | 4B | no disponible | sin benchmarks publicados | Apache-2.0 | publico en HF, 0 descargas |
| Qwen/Qwen3-4B-GGUF (origen) | 4B | no disponible en la informacion | no disponible | Apache-2.0 | publico en HF, modelo oficial |
| yuri1921/Qwen3-4B-Instruct-GGUF (fuente del bloque) | 4B | no disponible | no disponible | no disponible | publico en HF |

Observacion: este contenedor es funcionalmente equivalente al GGUF de origen en cuanto a pesos; la diferencia es el formato de empaquetado y la integracion con Nexus Architect, no el rendimiento del modelo.

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tune: el Bloque 1 es identico byte a byte al GGUF de origen, por lo que cualquier defecto o limitacion de Qwen3-4B Q4_K_M se hereda sin cambios.
- Los Bloques 2 y 3 estan vacios; el autor indica que no hay "plastic reserve", "hippocampus" ni registros de trading-mode, por lo que no debe esperarse ninguna capacidad adicional anunciada por el nombre "Hybrid".
- Formato propietario AGIX v3: solo consumible por la aplicacion Nexus Architect y llama.rn; para usarlo en llama.cpp, Ollama o vLLM hay que extraer manualmente el GGUF.
- Cuantizacion Q4_K_M: perdida de precision respecto a los pesos en punto flotante; puede degradar tareas de codigo y matematicas en comparacion con cuantizaciones mayores.
- Repositorio con 0 descargas y 1 like: no hay evidencia comunitaria de uso en produccion ni verificacion independiente del contenedor.
- Idiomas soportados no declarados en la model card; no se garantiza un comportamiento determinado fuera de los idiomas cubiertos por Qwen3-4B.
- Riesgo de alucinacion: inherente a un LLM de 4B cuantizado; no se han publicado evaluaciones de seguridad ni de tasas de alucinacion.
- Licencia Apache-2.0 favorable para uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3-4B y de la aplicacion Nexus Architect.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yuri1921/Sovereign-Qwen3-4B-Hybrid-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- GGUF oficial de Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Fuente del bloque GGUF: https://huggingface.co/yuri1921/Qwen3-4B-Instruct-GGUF (referencia citada en la model card)
- SHA-256 del contenedor: `cdcd48fe46302c7cbc48fef01a65f54bac1c4e33a1166660dcd4945714965e44`
- SHA-256 del GGUF de origen: `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`
