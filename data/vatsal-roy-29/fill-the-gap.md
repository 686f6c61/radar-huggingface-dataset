# vatsal-roy-29/fill-the-gap

## Resumen

fill the gap es un conjunto de tres modelos de lenguaje de aproximadamente 14 millones de parametros, entrenados desde cero sobre unos 5 millones de tokens de codigo Python, con el objetivo de estudiar una unica tarea: rellenar un hueco oculto en medio de codigo real (code infilling). Lo desarrolla Vatsal Roy como proyecto de investigacion, y su interes no reside en la calidad del resultado sino en la comparacion controlada de tres objetivos de entrenamiento distintos sobre el mismo dato, el mismo tokenizador y la misma arquitectura.

Los tres modelos comparten una arquitectura Transformer con d_model 384, 6 capas y 6 cabezas, y solo difieren en como aprenden a escribir: prediccion del siguiente token (AR), fill-in-the-middle con layout PSM (AR-FIM) y difusion enmascarada con ELBO ponderado por 1/t (MDLM). Esta ultima variante, de atencion bidireccional, obtiene el mejor rendimiento en la tarea de relleno, con un 8,7 % de coincidencia exacta frente al 3,7 % y el 3,3 % de las alternativas autorregresivas.

Es relevante ahora porque aporta evidencia empirica reproducible, con tres semillas de entrenamiento por metodo y un bootstrap emparejado, de que la difusion enmascarada memoriza menos y generaliza mejor que la prediccion autorregresiva cuando el presupuesto de datos es muy limitado. Los modelos son deliberadamente diminutos y solo procesan Python; el autor los presenta explicitamente como objetos de investigacion, no como asistentes de programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (d_model 384, 6 capas, 6 cabezas); atencion causal en AR y AR-FIM, bidireccional en MDLM |
| Parametros totales | ~14 M por modelo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de entrenamiento de 256 tokens |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision de entrenamiento) |
| Idiomas soportados | codigo (Python exclusivamente) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.pt`); tokenizador BPE byte-level en JSON |

## Arquitectura y entrenamiento

Los tres modelos son Transformers pequenos con d_model 384, 6 capas y 6 cabezas de atencion, lo que suma unos 14 millones de parametros. AR y AR-FIM usan atencion causal y se entrenan con prediccion del siguiente token; AR-FIM aplica ademas el layout PSM (prefix-suffix-middle) en el 50 % de las filas, de modo que el modelo aprende a reordenar el codigo posterior al hueco delante del hueco. MDLM sustituye la atencion causal por atencion bidireccional y se entrena con difusion enmascarada: en cada paso se oculta una fraccion aleatoria de tokens y el modelo debe reconstruirlos todos, optimizando el ELBO ponderado por 1/t con parametrizacion SUBS. En inferencia rellena primero los huecos con mayor confianza y varios por paso.

Los datos proceden de `codeparrot/codeparrot-clean-valid`, filtrando ficheros `.py` de menos de 50 KB, con deduplicacion exacta y particion por repositorio en train, validacion y test, lo que evita fugas entre conjuntos. El total asciende a unos 5 millones de tokens de entrenamiento en ventanas de 256 tokens. El tokenizador es un BPE byte-level de 8.000 tokens entrenado solo con la particion de entrenamiento. La optimizacion usa AdamW (beta 0,9 y 0,95), learning rate constante de 1e-3 tras el calentamiento, batch de 64 y weight decay de 0,1. Cada ejecucion cabe en una unica GPU Kaggle T4: unos 5 minutos hasta la epoca 4 para AR y AR-FIM, y unas 2,5 horas para las 128 epocas de MDLM. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Relleno de huecos en codigo Python (code infilling): dado un prefijo y un sufijo, el modelo genera el fragmento intermedio con una longitud de hueco indicada explicitamente.
- Tres modos de inferencia segun el checkpoint: `infill_ar` (solo ve el codigo anterior al hueco), `infill_ar_fim_hybrid` (primer token en modo izquierda-derecha y el resto en modo FIM) e `infill_mdlm` (ve ambos lados y rellena por confianza).
- Decodificacion por pasos en MDLM: con `steps=4` completa el hueco en como maximo cuatro pasos, con un 8,2 % de coincidencia exacta frente al 8,7 % de la version completa.
- Generacion de texto condicionada a codigo, en el sentido limitado de completar fragmentos de Python.
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; la model card no menciona ninguna de estas capacidades.
- Capacidad multilingue limitada al lenguaje de programacion Python; el campo `language` de la model card es `code`.

## Casos de uso

- Investigacion sobre objetivos de entrenamiento: comparar de forma controlada prediccion autorregresiva, fill-in-the-middle y difusion enmascarada sobre el mismo corpus y la misma arquitectura, con tres semillas por metodo y bootstrap emparejado, para aislar el efecto del objetivo.
- Estudio de memorizacion en datasets pequenos: el modelo sirve para reproducir el fenomeno observado, en el que AR alcanza su mejor perdida de validacion en la epoca 4 y empeora hasta 8,25 bits/token en la epoca 128, mientras MDLM seguia mejorando en la epoca 128 con 4,54 bits/token.
- Docencia y divulgacion: los tres checkpoints caben en una GPU T4 y el entrenamiento completo de AR tarda unos 5 minutos, lo que permite explicar en clase las diferencias entre objetivos generativos con coste minimo.
- Prototipado de decodificadores de infilling: el repositorio incluye las funciones `infill_ar`, `infill_ar_fim_hybrid` e `infill_mdlm`, utiles como banco de pruebas para implementar y depurar estrategias de relleno por confianza antes de llevarlas a modelos mayores.
- Evaluacion de pipelines de infilling en entornos de investigacion: permite montar un banco de pruebas reproducible con 600 huecos retenidos (200 lineas sueltas, 200 expresiones y 200 bloques de 2 a 5 lineas de repositorios no vistos) y medir coincidencia exacta, porcentaje que parsea como Python y similitud de edicion.
- Demostracion interactiva: la demo publica en Vercel permite mostrar el comportamiento de cada metodo sobre fragmentos de Python sin infraestructura propia, util para articulos y presentaciones sobre generacion de codigo.

## Benchmarks y rendimiento

Resultados sobre 600 huecos retenidos, con tres semillas de entrenamiento por modelo:

| Modelo | Coincidencia exacta | Parsea como Python | Similitud de edicion |
|---|---|---|---|
| MDLM | 8,7 % | 69,7 % | 0,448 |
| AR | 3,7 % | 30,7 % | 0,353 |
| AR-FIM (decodificador hibrido) | 3,3 % | 26,2 % | 0,344 |

- La ventaja de MDLM es significativa en un bootstrap emparejado: +5,0 puntos sobre AR, con intervalo de confianza del 95 % de +3,0 a +7,0.
- Se mantiene frente a dos baselines mejorados: AR con dropout alcanza el 4,3 % y AR-FIM entrenado con layout SPM alcanza el 3,8 %.
- Se mantiene entre semillas: MDLM 8,7 % ± 0,3, AR 3,4 % ± 0,3, AR-FIM 3,0 % ± 0,3; la peor semilla de MDLM (8,3 %) supera la mejor de los demas (3,7 %). Los checkpoints publicados corresponden a la semilla 0.
- MDLM con `steps=4` obtiene un 8,2 % de coincidencia exacta.
- Todos los modelos reciben la longitud del hueco como informacion de entrada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan unos 56 MB por checkpoint en precision de entrenamiento (14 M de parametros), y el repositorio completo pesa 0,2 GB.
- GPU recomendadas: cualquiera con al menos 1 GB de memoria; el autor entreno cada ejecucion en una unica Kaggle T4.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) y tambien en CPU, como muestra el ejemplo de la model card con `load_model(..., "cpu")`.
- Opciones de despliegue: el codigo del repositorio GitHub sobre PyTorch, con las funciones de decodificacion `infill_ar`, `infill_ar_fim_hybrid` e `infill_mdlm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles de forma numerica; el coste dominante es el numero de pasos de decodificacion de MDLM, que puede limitarse a 4 pasos con una perdida de 0,5 puntos de coincidencia exacta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fill the gap (MDLM) | ~14 M | 256 tokens | Difusion enmascarada, infilling | MIT | Hugging Face y GitHub |
| fill the gap (AR) | ~14 M | 256 tokens | Autorregresivo causal | MIT | Hugging Face y GitHub |
| fill the gap (AR-FIM) | ~14 M | 256 tokens | Autorregresivo con layout PSM | MIT | Hugging Face y GitHub |
| Alternativas de infilling de codigo de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa interna entre los tres checkpoints es el eje del proyecto; no se han identificado en la informacion proporcionada modelos externos comparables en la misma franja de tamano y tarea.

## Limitaciones y advertencias

- Modelos de investigacion, no asistentes de programacion: son diminutos, solo procesan Python y la mayoria de sus respuestas son incorrectas, segun advierte el propio autor.
- Entrenados con unos 5 millones de tokens; los resultados pueden no trasladarse a modelos mayores, a otros lenguajes o a corpus mas amplios.
- Ventana de contexto de 256 tokens, insuficiente para ficheros completos o conversaciones multi-turno.
- Riesgo elevado de alucinacion y de codigo sintacticamente invalido: solo el 69,7 % de las salidas de MDLM parsea como Python, y el 30,7 % en el caso de AR.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, mas alla del sesgo de dominio hacia el subconjunto de Python de codeparrot.
- La licencia MIT permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion como generador de codigo.
- Los checkpoints AR y AR-FIM corresponden a la epoca 4 porque a partir de ahi empiezan a memorizar; usar epocas posteriores degradaria la generalizacion.
- El ejemplo de la model card usa `tokenizers` para cargar el tokenizador, pero el codigo de decodificacion vive en el repositorio GitHub, no en el repositorio de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vatsal-roy-29/fill-the-gap
- Codigo en GitHub: https://github.com/VatsalRoy/fill-the-gap
- Demo en vivo: https://fill-the-gap-roan.vercel.app
- Paper de investigacion (PDF): https://github.com/VatsalRoy/fill-the-gap/blob/main/paper/fill_the_gap.pdf
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
