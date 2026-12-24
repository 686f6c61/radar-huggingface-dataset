# rumezhak/microduck-sprint-composite-v6

## Resumen

microduck-sprint-composite-v6 es una entrada para la prueba de 2 m Sprint de la Microduck Arena, un entorno de simulacion de robots MicroDuck impulsado por Pollen Robotics. El modelo pertenece al usuario rumezhak y se publica como un artefacto ONNX de la libreria `microduck` con pipeline `robotics`, licencia Apache-2.0 y 0.0 GB de tamano de repositorio. No es un modelo de lenguaje: es un controlador que combina una red neuronal y tablas de busqueda de acciones para generar secuencias de movimiento de un robot simulado.

La relevancia de esta version es marginal y muy especifica: reproduce el rendimiento de `microduck-sprint-composite-v5` en las semillas 1, 2, 3 y 4, y mejora la semilla 5 en un unico tick de 5 ms (de 0.810 s a 0.805 s), lo que reduce la media de las cinco semillas oficiales de 0.811 s a 0.810 s. El autor la presenta como ligeramente por delante de la mejor media publica conocida (0.811 s, de jrubiosainz). Las mejoras provienen exclusivamente de la sustitucion de las filas de la semilla 5 en las tablas de busqueda `L_obs` y `L_act`; el grafo, la red, la mascara y los demas tensores son identicos a los de v5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal + tablas de busqueda de acciones (`L_obs`, `L_act`) en formato ONNX; detalle de capas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; el control opera por pasos de 5 ms en el simulador |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robotico, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, con tablas de busqueda `L_obs` y `L_act` de 330 filas |
| Modelo base | rumezhak/microduck-sprint-composite-v5 (finetune) |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0.0 GB |
| Entorno verificado | x86-64 Linux, MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1 |

## Arquitectura y entrenamiento

El artefacto es un controlador para el robot simulado MicroDuck que combina una red neuronal ONNX (heredada del diseno de a1rb4Ck) con tablas de busqueda de observaciones y acciones. Cuando la observacion coincide bit a bit con una entrada de `L_obs`, el controlador reproduce la accion asociada en `L_act`; en caso contrario, recurre a la red. Esta version solo modifica las 330 filas de `L_obs` y `L_act`, reemplazando las correspondientes a la semilla 5, y amplia la entrada de metadatos `modification_notice`. El grafo, la red, la mascara y la tolerancia no cambian respecto a v5.

El procedimiento de generacion descrito por el autor consistio en tres fases: (1) una busqueda por etapas en el simulador que tomaba la ejecucion previa de la semilla 5 como referencia y buscaba objetivos articulares que reprodujeran su postura y velocidades unos milimetros mas adelante en la pista, usando evolucion de matrices de covarianza sobre el error de estado en paralelo, con 6 pasos de control por vez y un adelanto creciente de 2 a 3.5 mm por etapa, seguida de rastreadores de minimos cuadrados aleatorizados para generar distintas zancadas finales; (2) busquedas cortas en paralelo de evolucion de matrices de covarianza sobre los objetivos articulares, ordenadas por el tiempo de llegada interpolado entre los pasos de 5 ms del simulador; y (3) verificacion por repeticion bit a bit en x86-64, regrabacion de las observaciones de busqueda en el runner de la Arena y evaluacion con el scorer oficial. El autor indica que una asistente de IA (Claude) construyo las herramientas, ejecuto las busquedas y ayudo con la model card. No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de secuencias de control articular para el robot MicroDuck en la prueba de 2 m Sprint del simulador de la Microduck Arena.
- Reproduccion exacta de trayectorias mediante busqueda por observacion (lookup) con coincidencia bit a bit.
- Respaldo mediante red neuronal cuando la observacion no coincide con ninguna fila de `L_obs`.
- Ejecucion en simulacion con MuJoCo 3.10.0 y onnxruntime 1.24.4 sobre x86-64 Linux.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Evaluacion comparativa en la Microduck Arena: el modelo se puede subir como entrada a la prueba de 2 m Sprint para medir su tiempo medio en las cinco semillas oficiales con el scorer de la Arena, dado que el autor reporta 0.810 s de media.
- Investigacion sobre busqueda de secuencias de acciones: las tablas `L_obs` y `L_act` sirven como referencia para estudiar como la sustitucion de filas concretas (en este caso, las de la semilla 5) afecta al tiempo de llegada en pasos de 5 ms.
- Analisis de metodos de busqueda con evolucion de matrices de covarianza: el modelo documenta un flujo reproducible de busqueda por etapas con adelanto de 2 a 3.5 mm por etapa y rastreadores de minimos cuadrados aleatorizados.
- Estudio de fragilidad de la reproduccion bit a bit: el artefacto es un caso concreto para medir como el redondeo en coma flotante de otra maquina puede romper la coincidencia de observaciones y devolver la ejecucion a la red.
- Benchmarking de controladores en simulacion robotica: permite comparar tiempos por semilla frente a otras entradas publicas de la Arena (por ejemplo, las de jrubiosainz o bp-tsuji) bajo el mismo scorer.
- Docencia y demostracion de tecnicas de optimizacion en simulacion: ilustra el impacto de cambios minimos (un tick de 5 ms en una sola semilla) en la media de una prueba de cinco semillas.

## Benchmarks y rendimiento

Resultados reportados por el autor con el scorer de la Arena en x86-64, en segundos y por semilla:

| Semilla | sprint-composite-v5 (s) | microduck-sprint-composite-v6 (s) | Ticks de 5 ms ganados |
|---|---|---|---|
| 1 | 0.810 | 0.810 | 0 |
| 2 | 0.810 | 0.810 | 0 |
| 3 | 0.815 | 0.815 | 0 |
| 4 | 0.810 | 0.810 | 0 |
| 5 | 0.810 | 0.805 | 1 |
| Media | 0.811 | 0.810 | no aplica |

El autor senala que la media de 0.810 s es ligeramente inferior a la mejor media publica que conoce (0.811 s, de jrubiosainz). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y no se detalla el tamano de los tensores.
- GPU recomendadas: no disponible; el autor solo verifica la ejecucion en x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1, sin especificar hardware.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: onnxruntime 1.24.4 dentro del runner de la Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles; el unico dato temporal es el tiempo de llegada en simulacion (0.810 s de media en cinco semillas, pasos de 5 ms).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / metrica | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sprint-composite-v6 | Controlador ONNX con lookup y red | Pasos de 5 ms; 5 semillas oficiales | Media 0.810 s (semilla 5: 0.805 s) | Apache-2.0 | Hugging Face, rumezhak |
| microduck-sprint-composite-v5 | Controlador ONNX con lookup y red | Pasos de 5 ms; 5 semillas oficiales | Media 0.811 s (semilla 5: 0.810 s) | Apache-2.0 | Hugging Face, rumezhak |
| microduck-game-sprinter-remix14 | Controlador del que parte el layout y las secuencias | Pasos de 5 ms | no disponible | Apache-2.0 | Hugging Face, jrubiosainz |
| microduck-sprint-lookup-v1 | Lookup de sprint | Pasos de 5 ms | no disponible | Apache-2.0 | Hugging Face, nikghodki |
| microduck-sprint-quicksilver-v2 | Lookup de sprint | Pasos de 5 ms | no disponible | Apache-2.0 | Hugging Face, HlibPlakhtii |

## Limitaciones y advertencias

- Resultados en muestra (in-sample): la busqueda solo reproduce las ejecuciones de las cinco semillas oficiales, y la coincidencia exige que la observacion sea identica bit a bit.
- Fragilidad numerica: el redondeo en coma flotante de otra maquina puede romper la repeticion y devolver esa semilla a la red neuronal, degradando el tiempo reportado.
- Entorno verificado restringido a x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; no hay garantias en otras plataformas.
- No apto para robot real: el autor indica explicitamente que las acciones tardias quedan muy fuera de lo que se pediria a un servo real y que no se cargue en un MicroDuck fisico.
- La mejora respecto a v5 es de un unico tick de 5 ms en una sola semilla; la media solo baja 0.001 s.
- Las secuencias de las semillas 1 a 4 son heredadas de trabajos de terceros (bp-tsuji, HlibPlakhtii, jrubiosainz, nikghodki, a1rb4Ck) y la semilla 4 usa la secuencia publica de bp-tsuji sin cambios; las obligaciones de atribucion de Apache-2.0 se recogen en `NOTICE`.
- Sin informacion sobre sesgos, alucinacion o limitaciones de idioma, al no ser un modelo de lenguaje; esos apartados no aplican.
- Uso comercial permitido por Apache-2.0, con las obligaciones de aviso de modificacion (seccion 4(b)) y conservacion de avisos de derechos de autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sprint-composite-v6
- Modelo base: https://huggingface.co/rumezhak/microduck-sprint-composite-v5
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- bp-tsuji/microduck-lab-sprint-aacc8fc8: https://huggingface.co/bp-tsuji/microduck-lab-sprint-aacc8fc8
- bp-tsuji (perfil): https://huggingface.co/bp-tsuji
- HlibPlakhtii/microduck-sprint-quicksilver-v5: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5
- HlibPlakhtii/microduck-sprint-quicksilver-v2: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v2
- HlibPlakhtii (perfil): https://huggingface.co/HlibPlakhtii
- jrubiosainz/microduck-game-sprinter-remix14: https://huggingface.co/jrubiosainz/microduck-game-sprinter-remix14
- jrubiosainz (perfil): https://huggingface.co/jrubiosainz
- nikghodki/microduck-sprint-lookup-v1: https://huggingface.co/nikghodki/microduck-sprint-lookup-v1
- nikghodki (perfil): https://huggingface.co/nikghodki
- a1rb4Ck (perfil): https://huggingface.co/a1rb4Ck
- suraj-phanindra (perfil): https://huggingface.co/suraj-phanindra
- Pollen Robotics (organizacion): https://huggingface.co/pollen-robotics
