# vitamin-browser/athelas-26b

## Resumen

Athelas-26B (`v112-s2`, Harness-12) es un adaptador LoRA de rango 64 publicado por el usuario vitamin-browser sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo independiente: se distribuye como pesos PEFT que deben cargarse sobre dicho base para funcionar. Su proposito concreto es la desofuscacion de codigo JavaScript y TypeScript (SourceMedic): recuperacion de nombres de propiedades mangleados y reconstruccion de la estructura de ficheros mediante un modulo llamado Module Architect.

La ficha declara 26B en el nombre del repositorio, pero la model card no detalla el reparto de parametros ni el contexto maximo. El pipeline registrado en Hugging Face es `image-text-to-text`, aunque toda la documentacion del autor describe tareas de analisis de codigo, lo que sugiere una configuracion de metadatos heredada del modelo base.

El interes practico esta en que el autor publica una tabla de evaluacion comparativa frente a su version anterior (`v110-s2`) sobre un conjunto ciego de 30 y 40 repositorios OSS no vistos, con metricas de F1 de variables, F1 de propiedades, ARI y Path F1. Es relevante como ejemplo de adaptador especializado con entrenamiento RL de una sola epoca sobre datos permisivos, orientado a un nicho tecnico muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 64 sobre modelo base; arquitectura del base no disponible |
| Parametros totales | No disponible (el nombre indica 26B; la model card no lo confirma) |
| Parametros activos | No aplica (no se declara MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT, libreria `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rank 64 entrenado sobre `thinkingmachines/Inkling-2-Mini`. El autor publica referencias de estado y de pesos del muestreador en Tracer/Tinker (`tinker://...`), lo que indica un flujo de entrenamiento gestionado con ese servicio. La model card no describe la arquitectura interna del modelo base ni su ventana de contexto.

El entrenamiento se declara como 100% sobre codigo de GitHub OSS con licencias permisivas (MIT, Apache-2.0, BSD, ISC), con RL de una sola epoca estricta (`<= 1.00x`) controlada mediante `r64_seen_ledger.py`. La ola 112 anade un corte `v2_frontier` estrictamente no visto y un conjunto limpio de `terser_mangle_props` con 68 clusters (51 con propiedades), 13 filas RL de Architect y 2 anclas SFT de Architect. Hiperparametros indicados: `lr=2.5e-8`, `kl=1.50`, `arch_sft_weight=0.25`, `arch_sft_batch=1`. Se declara cero solapamiento con el Blind Lockbox. No se indica numero total de tokens de entrenamiento.

## Capacidades

- Desofuscacion de codigo JavaScript y TypeScript: renombrado de variables (rename coverage) y recuperacion de nombres de propiedades mangleados.
- Reconstruccion de estructura de ficheros y modulos (Module Architect), con desambiguacion semantica de rutas duplicadas.
- Analisis de source maps en el contexto del harness SourceMedic (commit `5f90841`).
- Procesamiento de repositorios completos como unidad de entrada en las tareas de Architect (evaluado sobre conjuntos de 40 repositorios OSS).
- Capacidad multimodal declarada en metadatos (`image-text-to-text`), no documentada ni evaluada en la model card.
- Soporte de tool calling, agentes, modo de razonamiento o funciones generativas generales: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de seguridad de bundles de terceros: dado un fichero JavaScript minificado obtenido de una CDN, el adaptador propone nombres de variables y propiedades recuperados, lo que facilita revisar llamadas de red, acceso a `document.cookie` o envios a endpoints no documentados.
- Analisis de cumplimiento de licencias en codigo distribuido minificado: reconstruir nombres de modulos y propiedades permite localizar cabeceras y funciones reconocibles y verificar si un bundle incluye codigo con licencia incompatible.
- Reconstruccion de proyectos legacy sin fuentes: a partir de varios bundles minificados de una misma aplicacion, la tarea Architect agrupa ficheros y propone una estructura de directorios, util como punto de partida para reingenieria.
- Forense de incidentes en extensiones de navegador: los bundles de extensiones suelen venir mangleados; la recuperacion de propiedades mejora la legibilidad de los manejadores de eventos y reduce el tiempo de triaje.
- Integracion en un pipeline de CI/CD de revision de dependencias: el adaptador puede ejecutarse en modo batch sobre los artefactos de build de un proyecto para comparar el codigo ofuscado resultante con el esperado y detectar cambios no previstos.
- Formacion interna de equipos de frontend: generar versiones legibles de librerias minificadas para documentacion tecnica o para analisis de rendimiento, siempre con revision humana dada la tasa de acierto reportada.
- Investigacion sobre desofuscacion asistida: el adaptador sirve como linea base reproducible (con las metricas publicadas) para comparar metodos de recuperacion de nombres y reconstruccion de estructura.

## Benchmarks y rendimiento

Resultados publicados por el autor frente a la version anterior (`v110-s2`) sobre conjuntos ciegos propios:

| Benchmark | Metrica | `v110-s2` (anterior) | `v112-s2` (esta version) | Delta |
|---|---|---:|---:|---:|
| Blind Lockbox v1, Deobf (30 OSS no vistos) | STRICT / colisiones | 100% / 0 | 100% / 0 | 0 |
| Blind Lockbox v1, Deobf | Micro Var F1 | 36,08% | 36,56% | +0,48 pp |
| Blind Lockbox v1, Deobf | Soft vF1 | 37,75% | 38,31% | +0,56 pp |
| Blind Lockbox v1, Deobf | Micro Prop F1 | 10,45% | 13,24% | +2,79 pp |
| Blind Lockbox v1, Deobf | Rename coverage | 90,58% | 90,23% | -0,35 pp |
| Blind Lockbox v1, Architect (40 OSS no vistos) | Mean reward | 0,3812 | 0,4112 | +3,00 pp |
| Blind Lockbox v1, Architect | Valid rate | 80,0% | 82,5% | +2,50 pp |
| Blind Lockbox v1, Architect | Path F1 | 0,1664 | 0,2220 | +5,56 pp |
| Blind Lockbox v1, Architect | ARI | 0,3437 | 0,3893 | +4,56 pp |
| 80-item Architect Live (runtime) | Reward / ARI / Path F1 | 0,5387 / 0,4047 / 0,4400 | 0,5591 / 0,4620 / 0,4847 | +2,04 / +5,73 / +4,47 pp |
| Wide Bench (42 assets) | STRICT / vF1 / Soft vF1 / Exact | 42/42 / 56,16% / 60,72% / 44,80% | 42/42 / 56,04% / 60,70% / 44,69% | -0,12 / -0,02 / -0,11 pp |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas son de evaluacion interna del autor y no directamente comparables con modelos generalistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 54,9 GB, lo que refleja el tamano total del artefacto LoRA mas pesos asociados, no la huella de ejecucion.
- Al estar declarado como 26B y guardarse en safetensors, un ordende de magnitud razonable es 52 GB en BF16 o FP16 y aproximadamente 14-16 GB en cuantizacion de 4 bits para el caso denso, pero el autor no publica estas cifras ni si el base es MoE.
- GPU recomendadas: no disponible. Para el rango anterior seria necesario hardware de centro de datos (A100, H100) o varias GPU consumer de 24 GB en BF16; con cuantizacion baja podria caber en tarjetas consumer de 24 GB, sin confirmacion del autor.
- Opciones de despliegue: la libreria declarada es `peft`, por lo que se requiere cargar el base `thinkingmachines/Inkling-2-Mini` y aplicar el adaptador con PEFT o con la infraestructura que soporte la arquitectura del base. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athelas-26B (`v112-s2`) | 26B segun nombre, no confirmado | No disponible | LoRA para desofuscacion JS/TS y estructura de modulos | Apache 2.0 | Hugging Face, 250 descargas, 1 like |
| `thinkingmachines/Inkling-2-Mini` (modelo base) | No disponible | No disponible | Modelo base multimodal generico | No disponible | Requerido para ejecutar el adaptador |
| `v110-s2-h11` (version anterior de Athelas) | No disponible | No disponible | Mismo enfoque, version previa | Apache 2.0 | Referenciado por el autor, sin enlace |
| Otros modelos de desofuscacion de JS comparables | No disponible | No disponible | - | - | No identificados en la informacion disponible |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: sin el base `thinkingmachines/Inkling-2-Mini` los pesos no son utilizables.
- Valores absolutos bajos: Micro Prop F1 de 13,24% y Path F1 de 0,2220 sobre 40 repositorios indican que la mayoria de nombres de propiedades y rutas propuestos no coinciden con la verdad de referencia. No es apto para reconstruccion automatica sin revision humana.
- El rename coverage bajo ligeramente (-0,35 pp) y Wide Bench tambien retrocede de forma marginal, por lo que la mejora no es uniforme entre tareas.
- Las metricas provienen de evaluacion interna del autor sobre conjuntos ciegos propios; no hay validacion independiente ni comparacion con benchmarks publicos.
- Solo se declara soporte de ingles.
- El pipeline declarado (`image-text-to-text`) no coincide con las capacidades documentadas; conviene verificar el comportamiento real en multimodal antes de asumir que funciona en vision.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias que prevalezcan al combinarse; revisar la licencia de `thinkingmachines/Inkling-2-Mini`.
- El repositorio pesa 54,9 GB frente a 250 descargas y 1 like: el artefacto esta poco validado por terceros.
- Riesgo de alucinacion sobre nombres de propiedades plausibles pero inexistentes, dado que la tarea inferida por naturaleza permite salidas verosimiles sin evidencia directa en el bundle.
- Requiere el harness SourceMedic (commit `5f90841`) para reproducir los resultados; el comportamiento de las mismas entradas sin el harness no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/vitamin-browser/athelas-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Commit del harness SourceMedic citado en la model card: `5f90841`
- Papeles, blogs, repos adicionales o demos: no disponible en la informacion proporcionada.
