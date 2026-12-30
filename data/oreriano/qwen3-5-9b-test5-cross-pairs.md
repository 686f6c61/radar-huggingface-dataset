# oreriano/qwen3.5-9b-test5-cross-pairs

## Resumen

`qwen3.5-9b-test5-cross-pairs` es un repositorio de estudio publicado por el usuario oreriano que empaqueta seis snapshots independientes derivados de Qwen/Qwen3.5-9B para analizar por separado la contribucion del modelo y la del arnes de agente (harness) en tareas de interaccion con entornos. El repositorio no contiene un unico modelo, sino seis ramas que cruzan dos versiones del checkpoint (M0 y M3) con dos variantes de arnes (H0 y H3) sobre tres benchmarks de agentes: tau2-Bench, AppWorld y ALFWorld.

Cada rama incluye pesos completos en safetensors, tokenizador, configuracion de procesador, el arnes correspondiente, un runtime Pi 1.4.0 para Linux x86-64, sumas de comprobacion SHA256 y un fichero `pair.json`. El tamano total del repositorio es de 70,2 GB y cada emparejamiento individual pesa entre 18,92 GB (M3 + H0) y 19,41 GB (M0 + H3).

Su relevancia es metodologica: permite aislar cuanto aporta el ajuste del modelo frente al diseno del arnes en tareas de agentes, un factor habitualmente confundido en las evaluaciones publicadas. La licencia es Apache 2.0 y el modelo hereda la base Qwen3.5-9B de 9.000 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers, heredada de Qwen/Qwen3.5-9B (detalle interno no disponible) |
| Parametros totales | 9B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precision completa en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-9B, un transformer de aproximadamente 9.000 millones de parametros. El autor no documenta la arquitectura interna del base ni la composicion del dataset de preentrenamiento. Sobre esa base, el repositorio presenta dos condiciones de modelo: M0, el checkpoint original de Qwen3.5-9B sin ajuste adicional, y M3, un checkpoint especifico de ronda 3 por benchmark con todas las actualizaciones ya fusionadas en los pesos.

El componente diferencial es el arnes de agente. H0 corresponde al arnes inicial Pi 1.4.0 con las herramientas necesarias para interactuar con el entorno y sin extensiones aprendidas; H3 corresponde al arnes final seleccionado para cada benchmark (perfil H3r en tau2-Bench, H3b en AppWorld y H3 en ALFWorld). El diseno experimental cruza estos dos ejes de forma que cada rama aislа una de las cuatro combinaciones relevantes. No se documentan detalles sobre el metodo de ajuste de M3 (por ejemplo, SFT frente a RL) ni el numero de tokens empleados.

## Capacidades

- Interaccion con entornos mediada por herramientas en tareas de agente multi-paso.
- Razonamiento y ejecucion de politicas de dialogo en dominios de servicie al cliente (aerolinea, comercio minorista y telecomunicaciones en tau2-Bench).
- Resolucion de tareas API-centricas con objetivos verificables (AppWorld, metrica TGC).
- Navegacion y manipulacion de entornos de texto tipo mundo-juego (ALFWorld).
- Soporte de tool calling y function calling dentro del arnes Pi incluido en cada rama.
- Otras capacidades generales del base Qwen3.5-9B (generacion de texto, codigo, matematicas, multilingueismo): no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis experimental de contribuciones modelo/arnes: sirve para cuantificar cuanto del rendimiento en tareas de agente proviene del ajuste del modelo (M0 frente a M3) y cuanto del arnes (H0 frente a H3) en los tres benchmarks incluidos.
- Investigacion en agentes conversacionales multi-dominio: las ramas tau2-Bench permiten reproducir evaluaciones con un simulador de usuario fijo sobre M0 y endpoint separado, replicando el protocolo 3-domain macro pass@1.
- Evaluacion de agentes API-centricos: las ramas AppWorld permiten medir task goal completion (TGC) sobre tareas con estado de entorno verificable.
- Estudios de generalizacion en entornos de planificacion textual: las ramas ALFWorld permiten medir tasa de exito agregada sobre los conjuntos valid_seen (140 juegos) y valid_unseen (134 juegos).
- Reproducibilidad de resultados de investigacion: cada rama incluye SHA256SUMS para verificar integridad de pesos, tokenizador y runtime Pi, lo que facilita replicar exactamente las condiciones de evaluacion.
- Punto de partida para ajuste de agentes sobre Qwen3.5-9B: los snapshots M3 fusionados pueden reutilizarse como checkpoints de partida en pipelines propios de entrenamiento de agentes, siempre que se respete la licencia Apache 2.0.

## Benchmarks y rendimiento

Los datos disponibles son los de los sistemas originales (M0 + H0 y M3 + H3) sobre los que se seleccionaron los checkpoints y arneses. El autor advierte explicitamente de que los seis emparejamientos cruzados publicados en este repositorio NO tienen puntuaciones evaluadas en esta version.

| Benchmark | Original M0 + H0 | Original M3 + H3 | Metrica y split |
|---|---:|---:|---|
| tau2-Bench | 57,42 % | 66,19 % | 3-domain macro pass@1, train, n = 178 |
| AppWorld | 6,67 % | 36,67 % | TGC, train, n = 90 |
| ALFWorld | 36,86 % | 97,08 % | Success, valid_seen + valid_unseen, n = 274 |

Notas sobre estas cifras: tau2-Bench pondera por igual airline, retail y telecom; AppWorld reporta task goal completion; ALFWorld agrega los 140 juegos seen y los 134 unseen de validacion. Todas ellas proceden de los sistemas originales y corresponden a rendimiento in-sample, segun el propio autor.

## Requisitos de hardware

- Tamano por rama: entre 18,92 GB (M3 + H0) y 19,41 GB (M0 + H3), dominado por pesos en safetensors de 9B en precision completa.
- VRAM estimada: no disponible en la informacion proporcionada; como referencia generica, un modelo de 9B en precision de 16 bits ronda los 18-20 GB unicamente en pesos, mas activaciones y contexto.
- GPU recomendadas: no disponibles; el repositorio no documenta hardware objetivo.
- Cabeza en GPU de consumo: no disponible; cualquier prediccion requeriria cuantizacion, que el autor no publica.
- Opciones de despliegue: la informacion proporcionada solo menciona el servidor de inferencia separado que el usuario debe levantar aparte; no se citan vLLM, llama.cpp, Ollama ni TGI.
- Runtime incluido: Pi 1.4.0 para Linux x86-64, empaquetado en cada rama junto con los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| oreriano/qwen3.5-9b-test5-cross-pairs | 9B (base) | no disponible | Apache 2.0 | Snapshot experimental con arneses H0/H3 sobre 3 benchmarks de agentes |
| Qwen/Qwen3.5-9B | 9B | no disponible | Apache 2.0 | Modelo base generalista sin arnes ni ajuste por benchmark |
| Otros modelos de agente de ~9B | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no puede detallarse porque la informacion proporcionada solo identifica el modelo base Qwen3.5-9B. Frente a el, la diferencia esencial es el empaquetado del arnes Pi y los checkpoints M3 especificos por benchmark.

## Limitaciones y advertencias

- Los seis emparejamientos cruzados publicados no tienen puntuaciones evaluadas; las cifras de la tabla corresponden a los sistemas originales y son in-sample, no estimaciones limpias de generalization.
- Cargar los pesos no activa el arnes Pi: es obligatorio seguir el README de cada rama para configurar el entorno y levantar el servidor de inferencia.
- El repositorio excluye datos de benchmark, trazas en bruto, credenciales de servicio y servidores de inferencia; deben aportarse por separado.
- En tau2-Bench el simulador de usuario debe permanecer fijado en el checkpoint M0 en ambas condiciones y en un endpoint separado; ignorarlo invalida la comparacion.
- El repositorio mide 70,2 GB en total; descargar todo puede no ser necesario si solo se necesita una rama.
- Sesgos, riesgo de alucinacion y limitaciones idiomaticas: no disponibles en la informacion proporcionada; heredados del base Qwen3.5-9B no documentado aqui.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero consultar el fichero LICENSE y los avisos incluidos en cada snapshot.
- Caveat de produccion: el autor indica que las actualizaciones de M3 estan fusionadas y que H0 no carga extension aprendida; cualquier extension nueva debe gestionarse fuera de los snapshots.

## Enlaces

- Repositorio principal: https://huggingface.co/oreriano/qwen3.5-9b-test5-cross-pairs
- Rama tau2-Bench M0 + H3: https://huggingface.co/oreriano/qwen3.5-9b-test5-cross-pairs/tree/tau2-m0-h3
- Rama tau2-Bench M3 + H0: https://huggingface.co/oreriano/qwen3.5-9b-test5-cross-pairs/tree/tau2-m3-h0
- Rama AppWorld M0 + H3: https://huggingface.co/oreriano/qwen3.5-9b-test5-cross-pairs/tree/appworld-m0-h3
- Rama AppWorld M3 + H0: https://huggingface.co/oreriano/qwen3.5-9b-test5-cross-pairs/tree/appworld-m3-h0
- Rama ALFWorld M0 + H3: https://huggingface.co/oreriano/qwen3.5-9b-test5-cross-pairs/tree/alfworld-m0-h3
- Rama ALFWorld M3 + H0: https://huggingface.co/oreriano/qwen3.5-9b-test5-cross-pairs/tree/alfworld-m3-h0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
