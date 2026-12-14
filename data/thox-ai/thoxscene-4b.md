# Thox-ai/ThoxScene-4B

## Resumen

ThoxScene-4B es un ajuste fino (LoRA r64, versión `v2-lora-r64`) del modelo Qwen3.5-4B, desarrollado por THOX.ai a partir del checkpoint intermedio `ccore/Qwen3.5-4B-3D-Coder`. Su propósito es muy concreto: convertir una descripción en lenguaje natural de una escena 3D en un único fichero HTML autocontenido que renderiza una escena interactiva con Three.js, incluyendo geometría, materiales, iluminación, animación y controles de cámara en línea. Está pensado para ejecutarse en los dispositivos propios de THOX (ThoxMini y ThoxClip, ambos con SoC Allwinner A733 y 12 GB de RAM) mediante Ollama, con un GGUF Q4_K_M de 2,71 GB y una ventana de contexto de 32.768 tokens.

El modelo se presenta explícitamente como una "baseline documentada", no como un lanzamiento que haya superado los umbrales de promoción predefinidos por el programa de desarrollo. En la evaluación de render con 24 escenas retenidas, consigue 17/24 escenas válidas a la primera (70,8 %), frente al 20,8 % del modelo base upstream, con un 91,7 % de JavaScript sintácticamente válido y un 4,2 % de truncamiento al alcanzar el límite de tokens. Un segundo intento de ajuste completo rindió peor, y el autor publica ambos registros sin mover los umbrales fijados de antemano.

La relevancia actual del modelo reside en su nicho: generación de código 3D ejecutable en hardware de gama baja, con cuantizaciones pequeñas y compatibilidad con llama.cpp y Ollama. No obstante, conviene subrayar que la model card mezcla dos conjuntos de cifras: las de la evaluación estándar THOX (GSM8K, MATH, ARC-C, tool calling) medidas el 2026-12-03, y las de la evaluación de render de la tarjeta anterior, que el propio autor advierte que no fueron remedidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), ajuste fino LoRA sobre `ccore/Qwen3.5-4B-3D-Coder` |
| Parametros totales | No disponible con verificacion; el nombre comercial indica 4B y el repo contiene safetensors de 9,08 GB (compatible con ~4B en FP16/BF16) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (segun la tabla de dispositivos) |
| Tipos de cuantizacion | Q4_K_M (2,71 GB), Q5_K_M (3,07 GB), Q8_0 (4,48 GB), FP16 safetensors (9,08 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16 y adaptador LoRA), GGUF (Q4_K_M, Q5_K_M, Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de la familia Qwen3.5, un transformer denso de aproximadamente 4.000 millones de parametros, y se construye en dos etapas: primero sobre el checkpoint `ccore/Qwen3.5-4B-3D-Coder` (ya especializado en generacion de codigo 3D) y despues mediante un ajuste fino LoRA con rango 64 (`v2-lora-r64`). El adaptador LoRA publicado ocupa 520 MB en safetensors, lo que es coherente con un rango 64 aplicado sobre una base de este tamano. El autor menciona tambien un intento alternativo de ajuste completo (full fine-tune) que obtuvo peores resultados en la evaluacion de render y que no se distribuye como build principal.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card indica que el modo thinking esta activado en las evaluaciones y que el prompt de sistema propio de la pagina se sustituye por uno generico para medir los pesos, la plantilla y los ajustes. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal; la unica advertencia tecnica relevante es desactivar MTP (multi-token prediction) en LM Studio para esta familia de modelos.

## Capacidades

- Generacion de codigo 3D: produce un unico fichero HTML autocontenido con una escena Three.js interactiva (geometria, materiales, iluminacion, animacion y controles de camara).
- Generacion de codigo general y JavaScript, con un 91,7 % de validez sintactica en la evaluacion de render retenida.
- Razonamiento matematico: 81,3 % en GSM8K y 62,0 % en MATH niveles 1-4 segun la evaluacion estandar THOX.
- Razonamiento de sentido comun y científico basico: 92,7 % en ARC-Challenge.
- Tool calling / function calling nativo: 95,2 % de llamadas nativas realizadas y 49,3 % de coincidencia exacta en 146 prompts retenidos; 98,0 % de abstención correcta cuando ninguna herramienta encaja.
- Modo thinking activable (etiquetas think), usado en todas las evaluaciones publicadas.
- Capacidades conversacionales multi-turno dentro de la ventana de 32.768 tokens.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Generacion de escenas 3D educativas: un docente describe un sistema solar o una celula y el modelo devuelve un HTML con Three.js que el alumno puede rotar y explorar en el navegador, sin instalar nada.
- Prototipado rapido de demos 3D para producto: a partir de una descripcion textual se obtiene una escena interactiva que sirve como maqueta para validar ideas antes de invertir en un pipeline de modelado profesional.
- Herramientas internas en dispositivos THOX: el modelo corre en ThoxMini y ThoxClip con 9.245 MB de RAM pico medidos en Q4_K_M, lo que permite ofrecer generacion de escenas 3D offline en hardware de 12 GB.
- Asistente de visualizacion para configuradores: generar variantes de una escena (cambiar materiales, iluminacion o disposicion) mediante prompts en lenguaje natural, integrado en un chat de atencion al cliente o en una herramienta de ventas.
- Generacion de contenido para pipelines de CI: el HTML resultante es autocontenido, de modo que se puede validar automaticamente (parseo, ejecucion headless, captura de pantalla) y usar como prueba de regresion del propio modelo o de la app que lo consume.
- Automatizacion con tool calling: con un 95,2 % de llamadas nativas y un 98,0 % de abstencion correcta, puede actuar como planificador que decide que herramienta invocar en flujos de agentes ligeros sobre dispositivos.
- Ensenanza de programacion grafica: el codigo generado sirve como punto de partida legible para que estudiantes de WebGL/Three.js lo modifiquen y experimenten.

## Benchmarks y rendimiento

Evaluacion estandar THOX (una ejecucion el 2026-12-03, Ollama 0.40.17, 150 items por conjunto, thinking activado, semilla por item, prompt de sistema generico):

| Test | Base | ThoxScene-4B |
|---|---|---|
| GSM8K (exactitud) | no medido | 81,3 % |
| MATH L1-4 (exactitud) | no medido | 62,0 % |
| ARC-Challenge (exactitud) | no medido | 92,7 % |
| Tool calls: llamada nativa realizada | no medido | 95,2 % |
| Tool calls: coincidencia exacta | no medido | 49,3 % |
| Sin llamada cuando ninguna herramienta encaja | no medido | 98,0 % |
| GSM8K: tokens medianos de respuesta | no medido | 802 |
| MATH: tokens medianos de respuesta | no medido | 1.318 |
| ARC: tokens medianos de respuesta | no medido | 341 |

Evaluacion de render retenida (24 escenas, tarjeta anterior, no remedida para la pagina actual):

| Metrica | Base upstream | ThoxScene-4B |
|---|---|---|
| Escenas validas de render a la primera | 20,8 % | 70,8 % (17/24) |
| JavaScript sintacticamente valido | no disponible | 91,7 % |
| Truncamiento en el limite de tokens | no disponible | 4,2 % |

El autor advierte que los conjuntos son pequenos (±4 puntos a 150 items, ±7 a 50) y medidos en un solo PC, por lo que diferencias cercanas deben tratarse como empates. No hay columna de base en la evaluacion estandar porque no se encontro tag de Ollama ni GGUF publico del modelo base.

## Requisitos de hardware

- VRAM/RAM para inferencia: Q4_K_M ocupa 2,71 GB en disco y alcanza 9.245 MB de RAM pico medidos en ThoxMini/ThoxClip con contexto de 32.768; Q5_K_M 3,07 GB; Q8_0 4,48 GB; FP16 safetensors 9,08 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU consumer con 8 GB o mas puede alojar las cuantizaciones Q4 y Q5; Q8_0 requiere alrededor de 6-8 GB efectivos contando contexto, y FP16 alrededor de 12 GB.
- Cabe en GPU consumer: si, en tarjetas tipo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes, usando GGUF.
- Despliegue: llama.cpp (build reciente con soporte Qwen3.5), Ollama (`ollama run Thox-ai/thoxscene-4b`), LM Studio (desactivando MTP para esta familia). vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. Solo se documentan los tokens medianos de respuesta por tarea (802 en GSM8K, 1.318 en MATH, 341 en ARC), que sirven como referencia de verbosidad, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxScene-4B | ~4B (no verificado) | 32.768 | Generacion de escenas Three.js en HTML autocontenido | Apache 2.0 | GGUF y safetensors en HF, Ollama |
| Qwen3.5-4B (base) | ~4B | no disponible | Modelo generalista | no disponible en la informacion | HF |
| ccore/Qwen3.5-4B-3D-Coder | ~4B | no disponible | Codigo 3D | no disponible en la informacion | HF |
| Base upstream en evaluacion de render | ~4B | no disponible | Generacion de escenas | no disponible | 20,8 % de escenas validas a la primera |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo el 20,8 % de escenas validas del base upstream en la evaluacion de render. No se han identificado en la informacion otros modelos especializados en generacion de escenas Three.js con los que comparar directamente.

## Limitaciones y advertencias

- Modo de fallo residual conocido: disciplina de variables en generaciones largas, segun el propio autor; no es un lanzamiento que haya superado los umbrales de promocion predefinidos.
- El segundo intento de ajuste completo rindio peor que el LoRA r64 distribuido; el modelo debe tratarse como baseline documentada, no como version final.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion en APIs de Three.js y en la logica de la escena: un 8,3 % de las salidas no fueron JavaScript sintacticamente valido y un 29,2 % de las escenas no renderizaron correctamente a la primera.
- Coincidencia exacta en tool calling del 49,3 %: la llamada se realiza en el 95,2 % de los casos, pero el contenido exacto solo coincide la mitad de las veces, lo que exige validacion en produccion.
- Evaluaciones con conjuntos pequenos (150 items, ±4 puntos de margen) y una sola ejecucion en un unico PC; no hay columna de comparacion con el base en la evaluacion estandar.
- Las cifras de la evaluacion de render proceden de la tarjeta anterior y el autor indica que no fueron remedidas para la pagina actual.
- El tamano del repo (33,8 GB) incluye multiples formatos y duplicados de safetensors; conviene descargar solo el fichero necesario.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5 conviene revisar los terminos de la licencia del modelo base y de `ccore/Qwen3.5-4B-3D-Coder`.
- En LM Studio es necesario desactivar MTP para esta familia de modelos.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxScene-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base intermedio: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Ejecucion en Ollama: `ollama run Thox-ai/thoxscene-4b`
- Assets de la model card: https://huggingface.co/Thox-ai/ThoxScene-4B/resolve/main/assets/thoxscene-4b-badges.png, `thoxscene-4b-stack.png`, `devices.png`, `thoxscene-4b-accuracy.png`, `thoxscene-4b-tools.png`, `thoxscene-4b-tokens.png`
- Papers, blogs y repos adicionales: no disponibles en la informacion proporcionada.
