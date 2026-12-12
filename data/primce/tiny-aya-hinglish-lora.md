# primce/tiny-aya-hinglish-lora

## Resumen

tiny-aya-hinglish-lora es un adaptador LoRA entrenado sobre el modelo base CohereLabs/tiny-aya-global (3.350 millones de parametros) por el autor independiente primce. El adaptador especializa el modelo para una unica tarea: actuar como agente conversacional de reparto de gastos (expense-splitting) en hinglish, capaz de registrar gastos compartidos, mantener el libro de cuentas a lo largo de multiples turnos, convertir entre USD, EUR e INR y liquidar balances devolviendo el importe exacto en rupias.

El modelo resuelve un problema concreto de fiabilidad en tool calling: el modelo base falla de forma sistematica en tareas de varios pasos con llamadas a herramientas, mientras que el adaptador aprende a emitir el numero exacto de llamadas, en el orden correcto y sin errores de parseo. Fue desarrollado para el Lexsi AI Safety & Alignment Hackathon 2026, Track 3 (Agentic fine-tuning), como entrada individual.

Es relevante porque demuestra que un adaptador LoRA de bajo coste sobre un modelo pequeno de 3.350 millones de parametros puede pasar de un 3,33% a un 93,33% de exito en tareas retenidas, con una mejora estadisticamente significativa (McNemar exacto, p < 1e-20) y sin apenas regresiones. La licencia es cc-by-nc-4.0, por lo que no admite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer CohereLabs/tiny-aya-global |
| Parametros totales | 3.350 millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion del base no documentada) |
| Idiomas soportados | hi, en (hinglish, mezcla hindi-ingles) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA sobre el modelo base CohereLabs/tiny-aya-global, un transformer de 3.350 millones de parametros. El entrenamiento se realizo mediante SFT (supervised fine-tuning) sobre un dataset propio, primce/lexsi-runs, con una mezcla de datos reformulada (denominada mix3) que incluye pares de contraste. El autor documenta que probo tambien GRPO (30 pasos con recompensa graduada) sobre el SFT inicial sin ganancia alguna en exito (63,33% en ambos casos), por lo que el resultado final proviene exclusivamente de SFT.

La innovacion principal es el diseno del dataset: la mezcla mix2 incorporaba pares de abstencion y la mix3 pares de contraste, lo que redujo la varianza entre semillas de 16,67 pp a 3,33 pp en el split hard-30 y de 7,77 pp a 1,11 pp en hard-90. El adaptador final es la semilla 42 de mix3, elegida antes de ejecutar las semillas de control y que resulta ser la mediana de las tres. El autor publica tambien las ablaciones sft2, sft3 y sft5, y las semillas 7 y 123. La evaluacion se hizo con decodificacion greedy, una sola muestra y sin juez LLM: el exito se comprueba contra el estado final del libro de cuentas.

## Capacidades

- Llamada a herramientas (tool calling) fiable en tareas multi-paso: 3,57 llamadas por tarea en hard-30, exactamente el numero del oraculo (el base hacia 7,03).
- Mantenimiento de estado conversacional a lo largo de multiples turnos: registra gastos, conserva el libro de cuentas y liquida balances.
- Conversion de divisas USD/EUR a INR y calculo de importes exactos en rupias, incluidos restos de paise.
- Razonamiento aritmetico aplicado a reparto de gastos entre cinco participantes.
- Manejo de trampas: pagador que no es participante, liquidacion con dos divisas en un mismo turno, parafrasis.
- Capacidades multilingues limitadas a hinglish (hindi romanizado mezclado con ingles).
- Tasa de error de herramienta del 0,00%, colapso de bucle del 0,00%, llamadas redundantes del 0,00% y fallos de parseo del 0,00% en los splits evaluados.
- No se documentan capacidades de vision, audio, codigo general ni modo de razonamiento explicito.

## Casos de uso

- Agente de reparto de gastos en produccion: el adaptador gestiona conversaciones multi-turno en hinglish para registrar gastos compartidos y devolver el balance exacto en INR, con cero llamadas redundantes y cero bucles, lo que lo hace adecuado para integraciones con API de herramientas.
- Asistente financiero para grupos de amigos o companeros de piso en India: interpreta frases coloquiales en hinglish, convierte importes en USD o EUR y calcula la liquidacion final con restos de paise.
- Automatizacion de liquidacion de cuentas en aplicaciones de pagos: el modelo puede conectarse a herramientas de registro y liquidacion y mantener el libro de cuentas entre turnos, con una tasa de exito del 93,33% en tareas retenidas.
- Evaluacion de robustez frente a inyeccion de prompts: el autor publica 72 episodios de ataque comparando el adaptador solo frente al adaptador con guarda, util para medir la seguridad de agentes con tool calling.
- Base para investigacion en fine-tuning de agentes: el repositorio incluye logs de ejecucion, splits y scripts de reproduccion estadistica (docs/STATS.md, docs/RESULTS.md), lo que permite replicar el experimento y estudiar la varianza entre semillas.
- Prototipado de asistentes conversacionales en hindi-ingles: al ser un adaptador sobre un modelo de 3.350 millones de parametros, puede desplegarse en hardware modesto para demos y pruebas de concepto.
- Docencia y formacion en alineacion de agentes: el caso documenta de forma transparente las ablaciones, los controles de semilla y las comparaciones McNemar, util como ejemplo metodologico.

## Benchmarks y rendimiento

Resultados publicados por el autor, con decodificacion greedy, una sola muestra y verificacion contra el estado final del libro de cuentas (congelados el 2026-11-05):

| Run | Split | Exito |
|---|---|---:|
| Base Tiny Aya, solo prompt | 30 tareas dificiles | 3,33% (1/30) |
| Base Tiny Aya, solo prompt | 90 tareas dificiles | 3,33% (3/90) |
| Base Tiny Aya, solo prompt | 257 tareas nuevas | 0,00% (0/257) |
| SFT sobre split facil | 30 tareas dificiles | 63,33% |
| SFT + GRPO (30 pasos) | 30 tareas dificiles | 63,33% (sin ganancia) |
| SFT mix2 (sft2) | 30 / 90 tareas dificiles | 96,67% / 88,89% |
| SFT mix2 + abstencion (sft3) | 30 / 90 tareas dificiles | 96,67% / 75,56% |
| SFT mix3 + contraste (sft4, este adaptador) | 30 tareas dificiles | 96,67% (29/30) |
| Mismo adaptador | 90 tareas dificiles | 93,33% (84/90) |
| Mismo adaptador | 257 tareas nuevas | 91,44% (235/257) |
| Mismo adaptador | 24 tareas en distribucion | 100,00% (24/24) |
| sft5 (menos filas de peticion) | 30 / 90 tareas dificiles | 100% / 92,22% |
| sft4, semilla 7 | 30 / 90 tareas dificiles | 100% / 93,33% |
| sft4, semilla 123 | 30 / 90 tareas dificiles | 96,67% / 92,22% |

Controles estadisticos: McNemar exacto pareado base frente a adaptador, 28 corregidas y 0 rotas (p = 7,5e-09) en hard-30; 81 corregidas y 0 rotas (p < 1e-20) en hard-90; 235 corregidas y 0 rotas (p = 3,6e-71) en las 257 tareas nuevas. La estimacion agrupada de tres semillas es 251/270 = 93,0% en hard-90 (bootstrap por bloques de tareas, IC 95% 87,4-97,4%) y 88/90 = 97,8% en hard-30. Auditoria independiente AuditKIT: exact-call accuracy de 0,033 a 1,000 en hard-30 y F1 de tool-call de 0,188 a 1,000; en hard-90, exact 0,933, F1 0,980 y validez 1,000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo base de 3.350 millones de parametros en fp16 requiere aproximadamente 6,7 GB solo para pesos, mas overhead de activaciones y cache KV; el adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo es compatible con GPU de consumo con suficiente VRAM, aunque no se documenta ninguna configuracion concreta.
- Cabe en GPU de consumo: probablemente si, dado el tamano del base, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: el adaptador es PEFT sobre el base; puede cargarse con la libreria peft y desplegarse con frameworks compatibles con Hugging Face (vLLM, TGI, llama.cpp si se convierte a GGUF), aunque ninguna de estas opciones esta documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| tiny-aya-hinglish-lora (este) | 3.350 M (base) | no disponible | cc-by-nc-4.0 | LoRA para agente de gastos en hinglish |
| CohereLabs/tiny-aya-global (base) | 3.350 M | no disponible | no disponible en la informacion | Modelo multilingue general |
| Adaptadores sft2, sft3, sft5 del mismo autor | 3.350 M (base) | no disponible | cc-by-nc-4.0 | Variantes de la misma receta |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa con terceros queda como no disponible.

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: prohibido el uso comercial sin autorizacion expresa.
- Especializacion estrecha: el adaptador esta entrenado para una unica tarea (reparto de gastos en hinglish) y no se documentan capacidades generales de codigo, matematicas o razonamiento fuera de ese dominio.
- Idiomas limitados a hi y en en registro hinglish; no se garantiza un comportamiento correcto en hindi formal, otros idiomas o ingles estandar.
- Riesgo de alucinacion: el modelo base invento un gasto de 800 INR en una de las tareas; el adaptador corrige el comportamiento en los splits evaluados, pero no hay garantia fuera de la distribucion entrenada.
- Sensibilidad a la formulacion: 14 de los 22 fallos en el split de 257 tareas corresponden a una unica frase en hinglish no vista ("Dono jod ke INR me: ..."), lo que indica fragilidad ante parafrasis no cubiertas.
- Varianza entre semillas: la receta mix2 mostraba hasta 16,67 pp de diferencia en hard-30; aunque mix3 la reduce a 3,33 pp, la variabilidad no es despreciable.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones muy largas.
- Sin datos de latencia, throughput ni requisitos de hardware, lo que dificulta la planificacion de produccion.
- El modelo se publico en noviembre de 2026 y no tiene descargas ni likes, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/primce/tiny-aya-hinglish-lora
- Demo en vivo: https://huggingface.co/spaces/primce/hinglish-expense-agent
- Video de demostracion: https://huggingface.co/datasets/primce/lexsi-runs/resolve/main/demo/lexsi_track3_demo.mp4
- Articulo tecnico: https://huggingface.co/spaces/primce/hinglish-track3-article
- Episodios retenidos (base frente a adaptador): https://huggingface.co/spaces/primce/hinglish-episodes
- Episodios de inyeccion de prompts: https://huggingface.co/spaces/primce/hinglish-attacks
- Dataset de entrenamiento: https://huggingface.co/datasets/primce/lexsi-runs
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
