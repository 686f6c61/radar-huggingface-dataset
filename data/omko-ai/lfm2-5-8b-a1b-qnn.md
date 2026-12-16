# omko-ai/LFM2.5-8B-A1B-QNN

## Resumen

LFM2.5-8B-A1B-QNN es una distribucion cuantizada y empaquetada para NPU Hexagon de Qualcomm del modelo LFM2.5-8B-A1B de Liquid AI, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 8.000 millones de parametros totales y 1.000 millones activos por token. La publica omko-ai (Focsle AI Ltd.) como build optimizado para el Snapdragon 8 Elite Gen 5 (SM8850) en moviles Android, con un runtime propio (`omko`) sobre QAIRT 2.50.40.

El interes practico es el salto de rendimiento en dispositivo: segun la model card, alcanza 114 tokens/s en la NPU de un Xiaomi 17 Ultra frente a 54,3 tokens/s de llama.cpp Q4_0 convencional, con un peso de 2,73 GB y un pico de memoria de 2,7 GB, frente a 5,6 GB del build estandar. El contexto se limita a 2.048 tokens en esta distribucion.

Se trata de un artefacto de despliegue, no de un entrenamiento nuevo: los pesos provienen del modelo base y la calidad se evalua por divergencia KL respecto a BF16, no por benchmarks de tareas. Es relevante para quien quiera inferencia local de un MoE de 8B en movil con aceleracion NPU y sin depender de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, base LFM2.5 de Liquid AI |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | 1.000 millones (A1B) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Formato propio del build `omko` (2,73 GB, ~550 MB leidos por token); comparable a cuantizacion de 2-3 bits en tamano; el repo no detalla el esquema exacto |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt, it |
| Licencia | LFM 1.0 (identificador `lfm1.0`, licencia `other`) |
| Formato de pesos | Paquete QNN/NPU propio (no safetensors ni GGUF; el repo tambien incluye la rueda `omko-0.5.2-py3-none-any.whl`) |

Otros datos de la model card: tamano del repo 2,8 GB, runtime QAIRT 2.50.40, libreria `qnn`, pipeline `text-generation`, probado en Xiaomi 17 Ultra con Android 16.

## Arquitectura y entrenamiento

El modelo base es LFM2.5-8B-A1B de Liquid AI, un modelo MoE con 8B parametros totales y 1B activos por token, disenado para inferencia eficiente. Esta distribucion no aporta entrenamiento nuevo: es una cuantizacion y compilacion de los pesos originales para el backend Hexagon NPU de Qualcomm, ejecutada con la herramienta `omko` (receta "Omko Fit v1").

La innovacion tecnica de este build no esta en el modelo sino en el empaquetado: reduce los pesos a 2,73 GB, lee unos 550 MB por token (frente a 1.021 MB de Q4_0) y dedica 1,5 ms por token a operaciones no ligadas a memoria (frente a 4,9 ms en Q4_0). El build consume 2,7 GB de memoria pico en el movil, menos de la mitad que llama.cpp Q4_0 (5,6 GB), y requiere 4 GB libres. La fidelidad de la ejecucion en NPU se mide contra su referencia en CPU: divergencia KL de 0,0021 y acuerdo top-1 del 98,4%, comparable a la variacion entre dos ejecuciones en CPU.

## Capacidades

- Generacion de texto conversacional en 10 idiomas (ingles, arabe, chino, frances, aleman, japones, coreano, espanol, portugues e italiano).
- Razonamiento y generacion de codigo heredados del modelo base LFM2.5-8B-A1B; la model card no detalla capacidades especificas ni benchmarks de tarea.
- Inferencia local en dispositivo con aceleracion NPU Hexagon, sin conexion a la nube.
- Modo conversacional de un solo turno amplio hasta 2.048 tokens de contexto.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional offline en movil: el modelo puede mantener dialogos en espanol y otros nueve idiomas sin enviar datos a servidores, con 114 tokens/s en NPU, suficiente para respuestas percibidas como instantaneas.
- Autocompletado y redaccion en aplicaciones Android: con 2.048 tokens de contexto cabe el historial reciente de un correo o nota, y el bajo consumo de memoria (2,7 GB) permite convivir con otras apps abiertas.
- Traduccion y resumen en dispositivo: los 10 idiomas soportados cubren los pares mas demandados en Europa y Asia; el limite de 2.048 tokens obliga a trocear documentos largos.
- Prototipado de aplicaciones de IA en movil para desarrolladores: la instalacion via `omko` y `adb` permite evaluar un MoE de 8B en hardware real sin infraestructura de servidor.
- Clasificacion y extraccion de informacion en local: tareas de etiquetado o extraccion de campos sobre textos cortos donde la privacidad exige no salir del telefono.
- Investigacion de cuantizacion y despliegue NPU: el repo publica divergencias KL y tasas de acuerdo top-1 frente a BF16 y otros builds, util como referencia metodologica para comparar esquemas de cuantizacion extremos (Q2/Q3).

## Benchmarks y rendimiento

Rendimiento en Xiaomi 17 Ultra (Hexagon NPU, 256 tokens generados, velocidad medida a prompt de 512 tokens):

| Build | Runtime | Tamano (GB) | tok/s | ms/token (prompt 512) |
|---|---|---:|---:|---:|
| LiquidAI Q4_0 | llama.cpp | 4,84 | 54,3 | 18,42 |
| RemySkye Q2_K_S | llama.cpp | 2,96 | 67,2 | 14,88 |
| RemySkye IQ2_XXS | llama.cpp | 2,32 | 50,4 | 19,85 |
| omko (este build) | omko | 2,73 | 114 | 8,77 |
| Original BF16 | - | 16,9 | - | - |

Latencia al primer token: 132 ms con prompt de 128 tokens, 310 ms con 512 y 627 ms con 1.024.

Calidad frente a BF16 (divergencia KL sobre 192 documentos, llama.cpp en ordenador):

| Build | Tamano (GB) | tok/s | KL media | KL p99,9 | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|
| LiquidAI Q4_K_M | 5,16 | 50,3 | 0,044 | 1,33 | 93,01% |
| LiquidAI Q4_0 | 4,84 | 54,3 | 0,064 | 1,84 | 91,50% |
| RemySkye Q3_K_M | 4,11 | 55,4 | 0,088 | 2,51 | 90,12% |
| Unsloth UD-Q2_K_XL | 2,93 | - | 0,213 | 4,54 | 84,55% |
| omko (este build) | 2,73 | 114 | 0,163 | 3,54 | 86,56% |
| RemySkye Q2_K_S | 2,96 | 67,2 | 0,367 | 6,48 | 79,58% |
| RemySkye IQ2_XXS | 2,32 | 50,4 | 0,598 | 8,10 | 73,10% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Movil Android con SoC Snapdragon 8 Elite Gen 5 (SM8850) y NPU Hexagon; probado en Xiaomi 17 Ultra con Android 16.
- Memoria: 2,7 GB de pico en el telefono y 4 GB libres necesarios durante la instalacion.
- Almacenamiento: 2,8 GB de descarga (modelo, programa NPU y paquete `omko`).
- Ordenador auxiliar con `adb`, `pipx` y el CLI de Hugging Face para instalar y desplegar en el telefono.
- Runtime obligatorio: Qualcomm QAIRT 2.50.40, descargable gratis del Software Center de Qualcomm; no se redistribuye en el repo por restricciones de licencia.
- Despliegue: solo mediante el paquete `omko` (comandos `omko chat`, `omko device install`, `omko doctor`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este artefacto.
- No cabe en GPU de consumo: es un build especifico para NPU movil, no para CUDA ni ROCm.
- Rendimiento: 114 tokens/s de generacion y 132-627 ms hasta el primer token segun longitud del prompt, con un ancho de banda de NPU medido de 75,8 GB/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dispositivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-QNN (este) | 8B totales / 1B activos | 2.048 | 114 tok/s en NPU SM8850, 2,7 GB pico | LFM 1.0 | Hugging Face, requiere QAIRT 2.50.40 |
| LFM2.5-8B-A1B Q4_0 (LiquidAI) | 8B totales / 1B activos | no disponible | 54,3 tok/s en llama.cpp NPU, 5,6 GB pico | LFM 1.0 | Hugging Face |
| LFM2.5-8B-A1B Q2_K_S (RemySkye) | 8B totales / 1B activos | no disponible | 67,2 tok/s en llama.cpp NPU, 2,96 GB | LFM 1.0 | Hugging Face |
| LFM2.5-8B-A1B IQ2_XXS (RemySkye) | 8B totales / 1B activos | no disponible | 50,4 tok/s en llama.cpp NPU, 2,32 GB | LFM 1.0 | Hugging Face |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base; no se dispone de datos de modelos MoE de 8B de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy corto: 2.048 tokens, insuficiente para documentos largos, historiales extensos o tareas de agente con muchos pasos.
- Cuantizacion agresiva: divergencia KL media de 0,163 y acuerdo top-1 del 86,56% frente a BF16; degrada el modelo respecto a Q4_K_M (KL 0,044) en tareas sensibles a precision.
- Dependencia de hardware: solo funciona en Snapdragon 8 Elite Gen 5 (SM8850); no es portable a otros SoC, GPU ni servidores.
- Dependencia de software propietario: exige QAIRT 2.50.40 de Qualcomm, cuya licencia impide redistribuirlo, y el runtime `omko` no es un estandar abierto.
- Licencia LFM 1.0: conviene revisar sus terminos de uso comercial antes de integrar el modelo en productos; no es una licencia permisiva tipo Apache o MIT.
- Riesgo de alucinacion inherente a un modelo de 8B con 1B parametros activos; no hay evaluacion publicada de fiabilidad en tareas facticas.
- La model card no documenta soporte de tool calling, agentes ni vision, por lo que no debe asumirse en produccion.
- El rendimiento medido depende de condiciones termicas: las pruebas se hicieron con NPU sin estrangulamiento y bateria por debajo de 33 grados Celsius.

## Enlaces

- Hugging Face: https://huggingface.co/omko-ai/LFM2.5-8B-A1B-QNN
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Liquid AI en Hugging Face: https://huggingface.co/LiquidAI
- Qualcomm Software Center (QAIRT 2.50.40): https://softwarecenter.qualcomm.com/
- Receta Omko Fit v1 y changelog: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
