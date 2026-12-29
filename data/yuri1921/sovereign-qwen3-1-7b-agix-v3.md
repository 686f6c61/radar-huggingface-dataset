# yuri1921/Sovereign-Qwen3-1.7B-AGIX-v3

## Resumen

Sovereign-Qwen3-1.7B-AGIX-v3 es un contenedor empaquetado en formato propietario AGIX v3 que envuelve, sin modificar, la cuantizacion Q4_K_M del modelo Qwen3-1.7B de Qwen (Alibaba), distribuida previamente por bartowski en `bartowski/Qwen_Qwen3-1.7B-GGUF`. Lo publica el usuario yuri1921 y su destino declarado es la aplicacion Android Nexus Architect, que extrae el bloque de pesos en el dispositivo y lo ejecuta mediante llama.rn.

El interes tecnico practico es acotado: no hay entrenamiento, ajuste fino ni cambios en los bytes del modelo. La ficha sirve para documentar que el repositorio contiene un envoltorio de un solo fichero con cabecera de 4096 bytes y tres bloques, de los cuales solo el primero (1282439584 bytes) lleva los pesos GGUF Q4_K_M originales. Es relevante para quien necesite verificar trazabilidad de artefactos o replicar el pipeline de empaquetado en Android, pero no aporta mejoras de capacidad respecto al modelo base.

La licencia declarada es Apache-2.0, heredada del modelo base. El repositorio ocupa 1,3 GB y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3 (según especificación del modelo original; no detallada en la model card) |
| Parametros totales | Aproximadamente 1,7 mil millones (herencia del nombre y del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante incluida en el contenedor) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | AGIX v3 (contenedor, pagina de 4096 bytes) con bloque interno GGUF v3 Q4_K_M |

Datos adicionales del contenedor:

| Campo | Valor |
|---|---|
| Fichero | `sovereign_qwen3_1_7b_instruct_v3.agix` |
| Tamano | 1282445312 bytes |
| SHA-256 contenedor | `c602137474861f9125438ee1d33437633a9a81e0fd643001c9aca2f964571a0f` |
| Cabecera | Magic `AGIX`, version 3, nombre `Sovereign-Qwen3-1.7B-Instruct-v3` |
| Bloque 1 | GGUF v3 Q4_K_M, offset 4096, 1282439584 bytes |
| Bloques 2 y 3 | Vacio, 0 bytes |
| Fichero fuente | `Qwen_Qwen3-1.7B-Q4_K_M.gguf` (1282439584 bytes) |
| SHA-256 fuente | `72c5c3cb38fa32d5256e2fe30d03e7a64c6c79e668ad84057e3bd66e250b24fb` |

## Arquitectura y entrenamiento

No se ha realizado ningun entrenamiento ni ajuste en este repositorio. La model card indica explicitamente que "nothing is trained during packing": el bloque 1 es byte a byte identico al GGUF Q4_K_M procedente de `bartowski/Qwen_Qwen3-1.7B-GGUF`. Por tanto, la arquitectura, la composicion del dataset y cualquier tecnica de alineacion (RLHF, DPO, etc.) corresponden integramente al modelo Qwen3-1.7B original, y la model card de este repositorio no proporciona detalles al respecto.

La unica innovacion atribuible al packager es el formato de contenedor AGIX v3: un unico fichero con cabecera de 4096 bytes, un campo de nombre y tres bloques de igual estructura. Los bloques 2 y 3 estan vacios y, segun el autor, el contenedor no incluye "plastic reserve", "hippocampus" ni registros de trading-mode. No se describe ningun mecanismo de atencion lineal, decodificacion especulativa ni adaptacion de contexto en este envoltorio.

## Capacidades

- Hereda, en la practica, las capacidades del modelo Qwen3-1.7B en cuantizacion Q4_K_M: generacion de texto, razonamiento y codigo, aunque la model card de este repositorio no las enumera ni las verifica.
- Ejecucion en dispositivo mediante `llama.rn`, segun indica el autor: la app Nexus Architect extrae el bloque 1 y lo carga con ese runtime.
- Compatibilidad con el ecosistema GGUF tras la extraccion, ya que los bytes del bloque 1 son identicos al fichero GGUF original.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingues: no disponible en la informacion proporcionada para este repositorio.
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada para este repositorio.

## Casos de uso

- Empaquetado y despliegue en Android: extraer el bloque 1 y cargarlo con llama.rn permite distribuir un LLM de 1,7B dentro de una app sin depender de descargas separadas de pesos.
- Verificacion de integridad de artefactos: comparar el SHA-256 del bloque 1 con `72c5c3cb38fa32d5256e2fe30d03e7a64c6c79e668ad84057e3bd66e250b24fb` permite auditar que no se ha alterado el modelo fuente.
- Replicacion de pipelines de contenedor propietario: sirve como ejemplo de referencia para implementar un parser AGIX v3 con cabecera de 4096 bytes y tabla de bloques.
- Inferencia local con restricciones de memoria: al tratarse de Q4_K_M, el peso ocupa alrededor de 1,28 GB, lo que permite ejecutarlo en dispositivos con poca memoria si el runtime lo soporta.
- Aplicaciones de asistente de texto en movil: el modelo base de 1,7B es adecuado para tareas de generacion corta y clasificacion, siempre que la app gestione la latencia.
- Evaluacion comparativa de cuantizaciones: al conservar los bytes exactos del GGUF de bartowski, se puede contrastar su comportamiento frente a otras cuantizaciones del mismo modelo sin sesgo de reempaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del repositorio ni los metadatos de Hugging Face incluyen metricas de MMLU, HumanEval, GSM8K u otras. Tampoco se publican mediciones de latencia o throughput del runtime en Android.

## Requisitos de hardware

- VRAM para inferencia: el bloque GGUF Q4_K_M ocupa 1282439584 bytes (aproximadamente 1,19 GiB); el consumo real dependera del runtime y del contexto configurado.
- GPU recomendadas: no disponible. El destino declarado es Android con llama.rn, por lo que el dispositivo objetivo tipico seria un movil con aceleracion por CPU o GPU integrada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de los pesos, aunque el repositorio no documenta pruebas en RTX, A100 ni H100.
- Opciones de despliegue: llama.rn en la app Nexus Architect. Tras extraer el bloque 1, el fichero GGUF resultante puede usarse con runtimes compatibles con GGUF (llama.cpp, Ollama, etc.), aunque este uso no lo documenta el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yuri1921/Sovereign-Qwen3-1.7B-AGIX-v3 | ~1,7B | No disponible | No disponible | Apache-2.0 | Hugging Face (0 descargas) |
| bartowski/Qwen_Qwen3-1.7B-GGUF | ~1,7B | No disponible en la informacion proporcionada | No disponible | Apache-2.0 (según model card citada) | Hugging Face |
| Modelo Qwen3-1.7B original | ~1,7B | No disponible en la informacion proporcionada | No disponible | Apache-2.0 (según model card citada) | Repositorio oficial de Qwen |

La diferencia sustantiva entre las tres entradas no es de capacidad: Sovereign-Qwen3-1.7B-AGIX-v3 contiene los mismos bytes que el fichero Q4_K_M de bartowski, solo reencapsulados en AGIX v3. Cualquier comparativa de calidad o rendimiento deberia remitirse al modelo base.

## Limitaciones y advertencias

- No aporta ninguna mejora sobre el modelo base: el bloque 1 es byte a byte identico al GGUF Q4_K_M original.
- El formato AGIX v3 es propietario y solo el autor lo documenta; no hay especificacion publica, libreria de referencia ni pruebas de terceros.
- Riesgo de alucinacion y sesgos: no documentados en este repositorio; son los inherentes al modelo Qwen3-1.7B en cuantizacion Q4_K_M.
- Contexto e idiomas: la model card no declara longitud de contexto ni idiomas; debe consultarse la documentacion del modelo base antes de asumir prestaciones.
- Dependencia del empaquetado: el uso previsto exige el runtime llama.rn y el parser AGIX de la app Nexus Architect; sin ellos, solo es util el bloque 1 extraido.
- Estado del repositorio: 0 descargas y 0 likes, creado y actualizado el 2026-12-29, sin historial de mantenimiento.
- Licencia: Apache-2.0 heredada del modelo base; se incluyen `licenses/LICENSE-APACHE-2.0.txt` y `licenses/NOTICE.txt` en el repositorio, pero deben revisarse las condiciones del modelo base original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yuri1921/Sovereign-Qwen3-1.7B-AGIX-v3
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen_Qwen3-1.7B-GGUF
- Fichero fuente: `bartowski/Qwen_Qwen3-1.7B-GGUF/Qwen_Qwen3-1.7B-Q4_K_M.gguf`
- Runtime llama.rn: no disponible en la informacion proporcionada
- Aplicacion Nexus Architect: no disponible en la informacion proporcionada
