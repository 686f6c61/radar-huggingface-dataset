# Sentovara/Sentinel-3Bv5-GGUF

## Resumen

Sentinel-3Bv5-GGUF es la version cuantizada en formato GGUF de Sentinel-3Bv5, un modelo de lenguaje de aproximadamente 3.075 millones de parametros (3B) desarrollado por Sentovara y orientado especificamente a la llamada a funciones (tool calling) y la construccion de agentes. El modelo deriva de la familia SmolLM3, segun las etiquetas de la model card, y esta disenado para ejecutarse en local en equipos de consumo mediante Ollama o llama.cpp.

Su propuesta diferencial es un modelo de 3B que selecciona la herramienta correcta, encadena resultados entre pasos y solicita informacion cuando falta un dato, en lugar de inventarlo. La model card reporta resultados propios en BFCL v4 (Berkeley Function Calling Leaderboard) en modo `/no_think`, con 3.029 y 3.032 aciertos sobre 4.441 pruebas en dos ejecuciones, frente a 2.966 de la version v4.1.

La relevancia actual reside en que permite desplegar agentes con tool calling en portatiles sin GPU dedicada, con pesos de 1,92 GB (Q4_K_M) o 3,28 GB (Q8_0) y licencia Apache 2.0. El modelo esta publicado unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en SmolLM3 (transformer decoder-only); detalles internos no disponibles |
| Parametros totales | 3.075.098.624 (aproximadamente 3,08B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (1,92 GB), Q8_0 (3,28 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, la composicion del dataset ni el proceso de entrenamiento. Las etiquetas indican que el modelo parte de la familia SmolLM3 y que Sentinel-3Bv5-GGUF es una cuantizacion del modelo base Sentovara/Sentinel-3Bv5 (`base_model_relation: quantized`). No se dispone de datos sobre numero de tokens de entrenamiento, uso de RLHF, DPO u otras tecnicas de alineacion.

El unico detalle tecnico relevante documentado es el modo de ejecucion: las evaluaciones BFCL se realizaron en modo `/no_think`, lo que implica que el modelo base soporta etiquetas think para razonamiento explicito. La model card indica que el desarrollo estuvo liderado por Jonathan Harriss en Sentovara y que se construyo y probo con Claude (Anthropic); los creditos completos de fuentes de entrenamiento y atribucion remiten a la pagina del modelo completo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de la herramienta adecuada, encadenamiento de resultados entre pasos y solicitud de aclaracion cuando falta un dato.
- Uso en agentes con razonamiento multi-paso.
- Modo de razonamiento con etiquetas think (las pruebas se ejecutaron en modo `/no_think`).
- Capacidad de abstenerse de llamar a herramientas cuando no corresponde: en BFCL v4 registro 724/725 y 189/189 en las pruebas de "dejar las herramientas tranquilas".
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de vision, audio, codigo especializado ni matematicas avanzadas.

## Casos de uso

- Agentes locales de automatizacion personal: el modelo puede orquestar herramientas del sistema (calendario, ficheros, APIs locales) en un portatil con 2 GB de RAM libre gracias a la cuantizacion Q4_K_M, sin depender de servicios en la nube.
- Asistentes de atencion al cliente con integracion de APIs: su rendimiento en BFCL multi-turno (213/219 en la primera ejecucion) lo hace adecuado para conversaciones donde el usuario pide acciones concretas como consultar pedidos o modificar reservas.
- Pipelines de agentes en entornos con restricciones de privacidad: al ejecutarse en local con llama.cpp u Ollama, los datos no salen de la maquina, lo que encaja en sectores con requisitos de confidencialidad.
- Automatizacion de tareas administrativas: el modelo pregunta por los datos que faltan en lugar de inventarlos (comportamiento verificado en Q8_0), lo que reduce errores en formularios y flujos con campos obligatorios.
- Prototipado rapido de aplicaciones con function calling: la licencia Apache 2.0 y el formato GGUF permiten integrarlo en prototipos y productos comerciales sin coste de licencia.
- Enrutamiento de peticiones a herramientas en sistemas de bajo coste: su capacidad de decidir cuando llamar y cuando no (12/12 en "calls when it should, live") lo hace util como primera capa de un router de acciones.
- Despliegue en entornos embebidos o edge con CPU: el tamano de 1,92 GB en Q4_K_M permite ejecucion en dispositivos con 4 GB de RAM.

## Benchmarks y rendimiento

Resultados propios de Sentovara en BFCL v4, ejecutados con el kit oficial en modo `/no_think`. Las puntuaciones corresponden al modelo completo; la model card advierte que los ficheros cuantizados pueden diferir ligeramente.

| BFCL v4 | Pruebas | v4.1 | V5 (dos ejecuciones) |
|---|---:|---:|---:|
| Conversaciones multi-turno | 800 | 192 | 213 / 219 |
| Llamadas a herramientas en vivo | 1.351 | 885 | 911 / 904 |
| Llamadas a herramientas estandar | 1.150 | 967 | 980 / 983 |
| Deja las herramientas tranquilas, en vivo | 884 | 725 | 724 / 725 |
| Deja las herramientas tranquilas, estandar | 240 | 186 | 189 / 189 |
| Llama cuando debe, en vivo | 16 | 11 | 12 / 12 |
| Total | 4.441 | 2.966 | 3.029 / 3.032 |

Pruebas cualitativas declaradas por el autor: ambos ficheros se probaron en Ollama y llama.cpp con llamadas encadenadas, detalles faltantes y trabajos que la herramienta no puede hacer. Q8_0 supero todas las comprobaciones; Q4_K_M fallo una, en la que adivino una ciudad en lugar de preguntar por ella.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M (fichero de 1,92 GB) y aproximadamente 4 GB con Q8_0 (fichero de 3,28 GB), sumando overhead de contexto y runtime.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con 4 GB o mas de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, etc.). Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; en Q4_K_M incluso en equipos solo con CPU y 4 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/Sentovara/Sentinel-3Bv5-GGUF:Q4_K_M`), llama.cpp; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Sentinel-3Bv5-GGUF | 3,08B | No disponible | Tool calling / agentes | Apache 2.0 | GGUF |
| SmolLM3 (familia base) | No disponible en la informacion | No disponible | LLM generalista | No disponible en la informacion | No disponible en la informacion |
| Alternativas de 3B con function calling | No disponible en la informacion | No disponible | Tool calling | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos concretos de la misma categoria. La unica referencia directa es la comparacion interna de la model card entre Sentinel-3Bv5 v4.1 (2.966/4.441 en BFCL v4) y V5 (3.029 y 3.032/4.441).

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue documentado.
- La longitud de contexto no esta especificada, lo que dificulta planificar casos de uso con conversaciones o documentos largos.
- Riesgo de alucinacion en detalles faltantes: la propia model card documenta que la cuantizacion Q4_K_M adivino una ciudad en lugar de preguntar en una de las pruebas; Q8_0 es la opcion recomendada cuando la precision en la solicitud de datos es critica.
- Los resultados de BFCL son ejecuciones propias del autor, no verificadas de forma independiente, y corresponden al modelo completo, no a los ficheros cuantizados.
- La model card advierte explicitamente: "Check each call before your app runs it", es decir, validar cada llamada a herramienta antes de ejecutarla en produccion.
- No se documentan sesgos conocidos ni datos de composicion del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero los creditos y fuentes de entrenamiento solo se detallan en la pagina del modelo completo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Sentovara/Sentinel-3Bv5-GGUF
- Modelo completo: https://huggingface.co/Sentovara/Sentinel-3Bv5
- Creditos y atribucion del modelo completo: https://huggingface.co/Sentovara/Sentinel-3Bv5#credits
- Fichero Q4_K_M: https://huggingface.co/Sentovara/Sentinel-3Bv5-GGUF/resolve/main/Sentinel-3Bv5-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/Sentovara/Sentinel-3Bv5-GGUF/resolve/main/Sentinel-3Bv5-Q8_0.gguf
- Licencia: https://huggingface.co/Sentovara/Sentinel-3Bv5-GGUF/blob/main/LICENSE
