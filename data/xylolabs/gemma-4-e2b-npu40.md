# Xylolabs/gemma-4-E2B-NPU40

## Resumen
Xylolabs/gemma-4-E2B-NPU40 es un artefacto derivado de google/gemma-4-E2B: el decodificador de texto del modelo base compilado para tarjetas NPU PCIe mediante el compilador xylonpu-compiler de Xylolabs. No es un modelo entrenado de cero, sino una cuantizacion y empaquetado orientados a ejecucion en aceleradores NPU especificos.

El unico fichero publicado es `gemma4_e2b_w8a16o16_global8.n40pack`, de 5,15 GB, con precision W8A16 (Global8). El repositorio ocupa 5,1 GB. La licencia de los ficheros compilados es la Xylolabs Proprietary License 1.0, mientras que el modelo original google/gemma-4-E2B permanece bajo Apache 2.0.

Su relevancia es limitada y especifica: sirve para desplegar el decodificador de texto de Gemma 4 E2B en hardware NPU compatible con n40pack. La model card advierte de que los ficheros usan un diseno de contenedor anterior y que npu40-rt solo podra cargarlos cuando copias convertidas sustituyan a las actuales en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto de google/gemma-4-E2B, compilado para NPU PCIe; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (Global8) |
| Idiomas soportados | en, ko, multilingual |
| Licencia | xylolabs-proprietary-1.0 (ficheros compilados); Apache 2.0 en el modelo base google/gemma-4-E2B |
| Formato de pesos | n40pack (`gemma4_e2b_w8a16o16_global8.n40pack`, 5,15 GB) |

## Arquitectura y entrenamiento
El artefacto no documenta arquitectura interna ni proceso de entrenamiento propio. Se trata de la salida del compilador xylo-npu-compiler aplicado al decodificador de texto de google/gemma-4-E2B en la revision `433813a669639fd7eaa83155828e9000ed357d53`, cuantizado a W8A16 con esquema Global8 y empaquetado en un contenedor n40pack para una tarjeta NPU PCIe.

La model card no detalla datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas del modelo base. Tampoco especifica si el empaquetado conserva componentes multimodales: solo se menciona que contiene el decodificador de texto.

## Capacidades
- Generacion de texto, segun el pipeline declarado (`text-generation`).
- Idiomas declarados: ingles, coreano y multilingue.
- No se documentan capacidades de razonamiento, codigo, matematicas o vision en la informacion disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes o razonamiento multi-paso.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta capacidad de audio ni multimodalidad.

## Casos de uso
- Despliegue en tarjetas NPU PCIe: cargar el paquete n40pack en una NPU compatible para ejecutar generacion de texto del decodificador de Gemma 4 E2B fuera de GPU convencional.
- Evaluacion de cadenas de compilacion NPU: usar el artefacto como banco de pruebas de xylo-npu-compiler y del runtime npu40-rt, comprobando precision W8A16 y compatibilidad de contenedor.
- Generacion de texto en ingles y coreano: emplear el decodificador en tareas de continuacion o sintesis de texto para esos idiomas declarados.
- Prototipos de inferencia en entornos con requisitos de licencia propietaria: integraciones donde el licenciamiento Xylolabs Proprietary 1.0 encaje con la politica interna.
- Pipelines de compilacion y validacion: generar paquetes derivados del modelo base y comparar su comportamiento frente al original en Apache 2.0.
- Investigacion sobre cuantizacion W8A16: analizar el impacto de Global8 en la calidad de generacion del decodificador de Gemma 4 E2B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/tamano del paquete: el fichero n40pack ocupa 5,15 GB; el repositorio completo, 5,1 GB.
- Hardware objetivo: tarjeta NPU PCIe compatible con n40pack y xylo-npu-compiler.
- GPU recomendadas: no disponibles; el artefacto esta orientado a NPU, no a GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime npu40-rt; vLLM, llama.cpp, Ollama o TGI no se mencionan como soportados.
- Latencia y throughput: no disponibles.
- Advertencia de compatibilidad: los ficheros actuales usan un diseno de contenedor anterior y npu40-rt solo puede cargarlos tras sustituirlos por copias convertidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-NPU40 | No disponible | No disponible | n40pack W8A16 | Xylolabs Proprietary 1.0 | Hugging Face (0 descargas) |
| google/gemma-4-E2B | No disponible | No disponible | Modelo original | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos de rendimiento ni de otros artefactos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Compatibilidad limitada: solo carga en runtime npu40-rt tras conversion de contenedor; el formato actual no es cargable directamente.
- Licencia propietaria: los ficheros compilados y textos estan bajo Xylolabs Proprietary License 1.0, con restricciones de uso comercial segun esa licencia, distinta del Apache 2.0 del modelo base.
- No se documentan sesgos conocidos; se heredarian del modelo base google/gemma-4-E2B.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Contexto e idiomas: solo se declaran en, ko y multilingual; no hay datos de longitud de contexto ni de calidad por idioma.
- Solo contiene el decodificador de texto; no se garantiza soporte multimodal del modelo base.
- Artefacto sin traccion: 0 descargas y 0 likes en el momento de la consulta.
- La precision W8A16 (Global8) puede degradar la calidad respecto al modelo original; no hay evaluaciones publicadas.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-NPU40
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Revision del modelo base: https://huggingface.co/google/gemma-4-E2B/tree/433813a669639fd7eaa83155828e9000ed357d53
- Compilador xylonpu-compiler: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
