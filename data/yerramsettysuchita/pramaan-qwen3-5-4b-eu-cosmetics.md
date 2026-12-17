# yerramsettysuchita/pramaan-qwen3.5-4b-eu-cosmetics

## Resumen

Pramaan es un conjunto de adaptadores LoRA para el modelo base Qwen/Qwen3.5-4B, desarrollados por el usuario yerramsettysuchita, que verifican listas de ingredientes cosméticos frente al Reglamento (CE) n.º 1223/2009 de la Unión Europea (anexos II a VI). La salida es un bloque JSON con etiquetas de veredicto que incluye flags con identificadores de regla, declaraciones de etiquetado obligatorias y nombres no verificables, acompañado de un máximo de dos frases.

El proyecto destaca por su enfoque de verificación: cada respuesta de entrenamiento de los adaptadores publicados fue comprobada y, cuando era incorrecta, reparada por un verificador de reglas construido a partir del texto legal. Ese mismo verificador puede certificar una respuesta afirmación por afirmación en tiempo de inferencia. Se publican tres brazos (E3, E4 y E5) con datos de entrenamiento y prompts distintos, lo que permite comparar el efecto de la cobertura multilingüe y de la inserción de filas de regla oracle en el prompt.

El alcance es exclusivamente informativo sobre regulación cosmética europea: no constituye asesoramiento médico, legal ni de seguridad, y cubre únicamente los anexos de la UE. Los adaptadores están bajo licencia Apache 2.0 y el repositorio ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B; rank 16, alpha 32, dropout 0, configuración all-linear |
| Parametros totales | No disponible (el adaptador es LoRA; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (decodificación con máximo 2.048 tokens nuevos) |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se publican en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | en, hi, te, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Modelo base | Qwen/Qwen3.5-4B (revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Libreria | peft |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 y alpha 32, con dropout 0, entrenados durante 2 épocas con tasa de aprendizaje 1e-4 (coseno, warmup del 3 %) y pérdida calculada solo sobre la respuesta. Los pesos LoRA cubren las proyecciones MLP de las 32 capas del modelo base y las proyecciones q, k, v y o de las 8 capas de atención completa; las otras 24 capas no tienen adaptador en la parte de atención. El entrenamiento se realizó con Adaption AutoScientist (una iteración, sin filas de aumento) con su configuración `all-linear`.

Los tres brazos publicados difieren en los datos y el prompt:

- E3: 2.000 filas mejoradas con Adaption y luego conservadas (79) o reparadas (1.921) por el verificador de reglas; el prompt contiene solo la pregunta.
- E4: las 2.000 filas de E3 más 2.804 filas certificadas en francés, hindi y telugu (total 4.804); el prompt contiene solo la pregunta. Las preguntas en francés, hindi y telugu provienen de un trabajo de traducción de Adaption: las 2.804 son idénticas a la salida de Adaption; la certificación conservó 73 respuestas y reparó las otras 2.731.
- E5: las 2.000 filas de E3 con filas de regla oracle insertadas antes de la pregunta; el prompt contiene filas de regla más la pregunta.

E1 y E5 usan recuperación oracle: sus prompts incluyen las filas de regla de la UE de cada nombre de entrada que el resolutor de nombres empareja. Las filas provienen del resolutor determinista que calculó las respuestas gold, por lo que el recall de recuperación en este benchmark es perfecto por construcción. El resolutor funciona con cualquier lista de ingredientes, pero su recall en etiquetas reales aún no se ha medido. La coincidencia simple de nombres, sin el resolutor, recupera el 97,2 % (validación) y el 96,6 % (test) de las filas de regla que necesitan las respuestas gold. El benchmark solo conservó listas que el resolutor podía leer al 70 % o más, por lo que el recall en etiquetas reales más difíciles sigue sin medirse.

## Capacidades

- Generación de texto con salida estructurada en un bloque JSON de veredicto (flags con identificadores de regla, declaraciones de etiquetado obligatorias y nombres no verificables).
- Verificación de listas de ingredientes cosméticos frente a los anexos II a VI del Reglamento (CE) n.º 1223/2009.
- Certificación de respuestas afirmación por afirmación en tiempo de inferencia mediante el verificador incluido en el paquete.
- Capacidades multilingües limitadas a inglés, hindi, telugu y francés (E4).
- Prompt builder `pramaan-prompt-v2` incluido en el paquete Python.
- No se declaran capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Revisión previa de etiquetas cosméticas: el modelo recibe la lista de ingredientes y devuelve un JSON de veredicto con las infracciones detectadas y los identificadores de regla, lo que permite a un equipo de cumplimiento normativo priorizar revisiones antes de comercializar un producto.
- Auditoría automatizada de catálogos: integrado en un pipeline que procesa fichas de producto en lote, el adaptador puede marcar ingredientes prohibidos o restringidos en los anexos II a VI y generar declaraciones obligatorias de etiquetado.
- Verificación con certificación en producción: el verificador incluido en `pramaan_package` puede comprobar afirmación por afirmación la salida del modelo, lo que permite descartar o marcar respuestas no certificadas antes de mostrarlas a un usuario final.
- Asistencia multilingüe en mercados europeos: el brazo E4 cubre inglés, francés, hindi y telugu, útil para equipos de cumplimiento que revisan etiquetas en varios idiomas o para fabricantes con proveedores en India.
- Generación de borradores de declaraciones de etiquetado: el modelo produce las declaraciones obligatorias asociadas a cada ingrediente restringido, que luego un revisor humano valida.
- Integración en herramientas internas de formulación: un equipo de I+D puede consultar rápidamente si una combinación de ingredientes requiere advertencias o restricciones de concentración antes de pasar a la fase de prototipado.
- Evaluación de modelos con recuperación oracle: el brazo E5 permite medir qué hace el modelo cuando recibe las filas de regla correctas, útil para equipos que investigan el efecto de la recuperación en tareas de cumplimiento normativo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre el conjunto Pramaan test_v1 (2.000 elementos, puntuado una sola vez). Ninguno de los valores está verificado de forma independiente (`verified: false`).

| Metrica | E3 | E4 | E5 |
|---|---|---|---|
| Exact answer, % (primaria) | 10,4 | 15,5 † | 24,8 |
| Flag F1, % | 55,2 | 63,3 † | 76,8 |
| Rule-ID consistency, % | 30,4 | 40,8 † | 99,9 |
| Hallucinated ingredients, % (menor es mejor) | 1,5 | 1,4 † | 0,6 |
| Parse rate, % | 96,1 | 96,5 † | 100,0 |
| Cited exact, % (secundaria, no predeclarada) | 0,9 | 1,7 † | 24,6 |

† En E4 la comprobación en fp32 no se ejecutó.

E5 usa recuperación oracle (filas de regla en el prompt), por lo que sus resultados no son comparables directamente con E3 y E4, que reciben solo la pregunta. Las métricas de E5 miden qué hace el modelo con las filas de regla correctas en mano.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El adaptador LoRA en safetensors ocupa parte de los 0,3 GB del repositorio; el modelo base Qwen3.5-4B debe cargarse aparte.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible (depende del modelo base y de la cuantización elegida).
- Opciones de despliegue: el repositorio incluye `examples/infer.py`, que renderiza el prompt como en entrenamiento y evaluación, carga el modelo base en la revisión fijada con un adaptador y devuelve la respuesta. Requiere `torch`, `transformers` y `peft`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El modelo es un adaptador LoRA especializado en cumplimiento del Reglamento (CE) n.º 1223/2009 sobre un modelo base de 4B, una categoría muy específica para la que no se dispone de alternativas documentadas.

## Limitaciones y advertencias

- Alcance restringido: solo cubre información regulatoria cosmética de los anexos II a VI de la UE. No es asesoramiento médico, legal ni de seguridad.
- Riesgo de alucinación: el autor declara una tasa de ingredientes alucinados del 1,5 % (E3), 1,4 % (E4) y 0,6 % (E5), por lo que puede inventar nombres de ingredientes.
- Exact answer bajo: entre el 10,4 % y el 24,8 % según el brazo, lo que indica que la respuesta exacta completa rara vez coincide con la gold.
- Consistencia de identificadores de regla limitada en E3 (30,4 %) y E4 (40,8 %); solo E5 alcanza el 99,9 %, y con recuperación oracle.
- Recall del resolutor de nombres sin medir en etiquetas reales: el benchmark solo conservó listas legibles al 70 % o más, por lo que el rendimiento en etiquetas más difíciles es desconocido.
- Resultados no verificados: todos los valores de benchmark tienen `verified: false` y E4 no pasó la comprobación en fp32.
- Idiomas limitados a inglés, hindi, telugu y francés; no se declara soporte de español.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe respetarse.
- El adaptador depende de la revisión fijada del modelo base (`851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`); otras revisiones pueden alterar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/yerramsettysuchita/pramaan-qwen3.5-4b-eu-cosmetics
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset Kaggle `pramaan-code`: no disponible como enlace directo en la información proporcionada.
