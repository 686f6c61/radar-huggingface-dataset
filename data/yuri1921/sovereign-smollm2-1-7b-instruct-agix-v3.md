# yuri1921/Sovereign-SmolLM2-1.7B-Instruct-AGIX-v3

## Resumen

Sovereign-SmolLM2-1.7B-Instruct-AGIX-v3 es un contenedor AGIX v3 de un solo archivo que empaqueta, sin modificar, el modelo GGUF cuantizado Q4_K_M de SmolLM2-1.7B-Instruct desarrollado por Hugging Face (HuggingFaceTB). El autor del contenedor es el usuario yuri1921, y el objetivo es facilitar la distribucion de un modelo de 1,7 mil millones de parametros para ejecucion en dispositivos Android mediante la aplicacion Nexus Architect, que extrae el bloque GGUF y lo ejecuta con llama.rn.

El modelo base, SmolLM2-1.7B-Instruct, es un transformer decoder-only de 1,7B de parametros orientado a instrucciones y uso en dispositivo. Este contenedor no introduce ningun entrenamiento adicional: el bloque 1 del archivo AGIX es byte a byte identico al GGUF original `smollm2-1.7b-instruct-q4_k_m.gguf` (1.055.609.536 bytes), y los bloques 2 y 3 estan vacios.

Su relevancia radica en el formato de empaquetado, no en mejoras de rendimiento: simplifica el despliegue en Android con un unico archivo verificable por SHA-256, aunque no aporta ninguna capacidad nueva respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B-Instruct) |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (bloque 1, GGUF v3) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | AGIX v3 (contenedor de un solo archivo; bloque 1 = GGUF v3 Q4_K_M) |

## Arquitectura y entrenamiento

El contenedor no modifica el modelo: el bloque 1 contiene el GGUF v3 Q4_K_M de SmolLM2-1.7B-Instruct sin cambios. La arquitectura, el dataset y el proceso de ajuste por instrucciones son los del modelo base HuggingFaceTB/SmolLM2-1.7B-Instruct. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; todos esos datos serian "no disponible" en el material proporcionado.

Como detalle tecnico del empaquetado, el archivo AGIX v3 tiene magia `AGIX`, version 3, paginacion de 4096 bytes y nombre de cabecera `Sovereign-SmolLM2-1.7B-Instruct-v3`. El bloque 1 comienza en el offset 4096 y mide 1.055.609.536 bytes; los bloques 2 y 3 estan vacios (0 bytes). La aplicacion Nexus Architect extrae el bloque 1 en el dispositivo y lo ejecuta con llama.rn. El archivo completo mide 1.055.617.024 bytes y su SHA-256 es `6668be3b5b325d5aac10d989f50b526b7c25bd87dde1e111f26da094ca3d44e0`.

## Capacidades

- Generacion de texto y seguimiento de instrucciones (heredadas del ajuste instruct de SmolLM2).
- Razonamiento basico y generacion de codigo acotada al tamano de 1,7B de parametros.
- Ejecucion local en dispositivos Android mediante llama.rn dentro de la aplicacion Nexus Architect.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se enumeran idiomas soportados.

## Casos de uso

- Asistente local en Android: la aplicacion Nexus Architect extrae el GGUF Q4_K_M del contenedor AGIX y ejecuta la inferencia con llama.rn, permitiendo generar texto sin conexion en el dispositivo con un unico archivo de 1,1 GB.
- Integracion en pipelines de distribucion de modelos: el formato de archivo unico con SHA-256 y estructura de bloques permite verificar integridad y desplegar el modelo en dispositivos gestionados de forma reproducible.
- Prototipado de aplicaciones on-device: desarrolladores que necesitan un modelo de 1,7B cuantizado a Q4_K_M pueden usar este contenedor para pruebas rapidas de inferencia local en Android sin gestionar archivos GGUF sueltos.
- Generacion de texto sin conexion en entornos restringidos: al ejecutarse completamente en el dispositivo, es apto para escenarios con conectividad limitada o requisitos de privacidad donde no se desea enviar datos a la nube.
- Educacion y demostraciones: el modelo base SmolLM2-1.7B-Instruct es pequeno y facil de ejecutar, util para demostraciones de IA generativa en movil con consumo de memoria moderado.
- Evaluacion del formato AGIX v3: este contenedor sirve como referencia para validar la extraccion de bloques, el manejo de cabeceras y la compatibilidad con llama.rn dentro del ecosistema Nexus Architect.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria estimada: el archivo pesa 1.055.617.024 bytes (aproximadamente 1,0 GiB). En ejecucion con Q4_K_M, la memoria necesaria supera ligeramente ese tamano por los estados de contexto y las capas de calculo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el objetivo declarado es ejecucion en dispositivos Android, no en GPU de escritorio.
- Opciones de despliegue: llama.rn dentro de la aplicacion Nexus Architect (extraccion del bloque 1 en el dispositivo). Otras opciones de despliegue del modelo base GGUF (vLLM, llama.cpp, Ollama, TGI) no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sovereign-SmolLM2-1.7B-Instruct-AGIX-v3 | 1,7B | No disponible | AGIX v3 (GGUF Q4_K_M) | Apache-2.0 | Repo con 0 descargas |
| SmolLM2-1.7B-Instruct-GGUF (modelo base) | 1,7B | No disponible | GGUF | Apache-2.0 | Repositorio oficial de HuggingFaceTB |
| Otras variantes cuantizadas de SmolLM2-1.7B | 1,7B | No disponible | GGUF | Apache-2.0 | No disponible en la informacion proporcionada |

La unica diferencia relevante respecto al modelo base es el formato de empaquetado AGIX v3 pensado para la aplicacion Nexus Architect; el contenido del modelo es identico.

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base SmolLM2-1.7B-Instruct.
- Riesgo de alucinacion: propio de un modelo de 1,7B de parametros; no hay evaluaciones publicadas en este contenedor.
- Limitaciones de contexto o idioma: no disponibles; no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0, con archivos NOTICE y licencia incluidos en el repositorio; permite uso comercial segun dicha licencia.
- Caveats para produccion: el contenedor no anade capacidades ni entrenamiento; los bloques 2 y 3 estan vacios y no incluye "plastic reserve", "hippocampus" ni "trading-mode records". El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, lo que reduce las senales de uso y validacion. El uso en produccion depende de la compatibilidad de llama.rn y de la aplicacion Nexus Architect con el formato AGIX v3.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yuri1921/Sovereign-SmolLM2-1.7B-Instruct-AGIX-v3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
