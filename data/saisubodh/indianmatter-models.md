# SaiSubodh/indianmatter-models

## Resumen

IndianMatter AI es un repositorio que agrupa 29 checkpoints, ensamblados y potenciales fundacionales orientados a ciencia de materiales, con enfasis en baterias de estado solido, generacion de estructuras cristalinas en formato CIF y prediccion de propiedades cristalinas. Lo publica el usuario SaiSubodh bajo licencia Apache 2.0 y ocupa aproximadamente 0,8 GB en disco. No es un unico modelo de lenguaje, sino una suite heterogenea que combina transformers autoregresivos, transformers de marcos de grupo espacial, ensamblados de stacking, redes neuronales de grafos (GNN) y potenciales interatomicos fundacionales.

La suite integra CrystaLLM (transformer autoregresivo que genera CIF a partir de formula quimica y grupo espacial), CrystalFormer (9 checkpoints de transformer sobre marcos de grupo espacial para energia de formacion, band gap, modulo volumetrico, modulo de cizalladura y energia del casco convexo), IonCast v5/v6 (ensamblado de stacking para conductividad ionica y energia de activacion), CHGNet 0.3.0 con pesos ajustados, M3GNet en dos variantes (MP-2021.2.8-PES y MatPES-PBE-2025.2), MACE-MP-0 en tamanos medium y small, y un pipeline compilado de prediccion multipropiedad denominado BFSY.

Su relevancia radica en reunir en un solo repositorio modelos que normalmente se distribuyen por separado (CrystaLLM, CrystalFormer, CHGNet, M3GNet, MACE, IonCast) con una arquitectura de despliegue aislada por contenedores Docker para evitar conflictos de dependencias entre familias. El repositorio no tiene descargas ni likes registrados en el momento de la consulta, lo que sugiere un proyecto reciente o poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite heterogenea: transformer autoregresivo (CrystaLLM), transformer sobre marcos de grupo espacial (CrystalFormer), ensamblado de stacking (IonCast), GNN con informacion de carga (CHGNet), GNN de potencial energetico (M3GNet), potencial fundacional (MACE-MP-0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio incluye checkpoints PyTorch; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La suite combina varias familias de modelos con propositos distintos. CrystaLLM es un transformer autoregresivo (variante `crystallm_v1_small`) que genera estructuras cristalinas en formato CIF condicionadas por formula quimica y grupo espacial. CrystalFormer emplea transformers sobre marcos de grupo espacial para predecir propiedades fisicas a partir de la estructura, con 9 checkpoints especializados en energia de formacion, band gap, modulo volumetrico, modulo de cizalladura y energia del casco convexo. IonCast v5/v6 es un ensamblado de stacking que predice conductividad ionica y energia de activacion, orientado a electrolitos de estado solido.

Los potenciales interatomicos incluyen CHGNet 0.3.0 (GNN con informacion de carga, con pesos ajustados), M3GNet en dos versiones (MP-2021.2.8-PES sobre MatGL 2.x y MatPES-PBE-2025.2 sobre MatGL 4.x) y MACE-MP-0 en tamanos medium (relajacion CIF en float64) y small (cribado rapido). El repositorio no detalla el numero de tokens, la composicion de los datasets de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. El despliegue recomendado por el autor es una arquitectura multi-contenedor Docker con entornos Python aislados por familia de modelo para evitar conflictos de dependencias.

## Capacidades

- Generacion de estructuras cristalinas en formato CIF a partir de formula quimica y grupo espacial (CrystaLLM).
- Prediccion de propiedades cristalinas: energia de formacion, band gap, modulo volumetrico, modulo de cizalladura y energia del casco convexo (CrystalFormer).
- Prediccion de conductividad ionica y energia de activacion en electrolitos de estado solido (IonCast v5/v6).
- Calculo de potenciales interatomicos y relajacion estructural mediante GNN con informacion de carga (CHGNet, M3Gnet, MACE-MP-0).
- Cribado rapido de materiales mediante la variante small de MACE-MP-0 y relajacion precisa en float64 con la variante medium.
- Pipeline compilado de prediccion multipropiedad (BFSY).
- Soporte de carga mediante `snapshot_download` de `huggingface_hub`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- Capacidades multilingues: no aplica; el modelo esta orientado a datos cientificos y el unico idioma declarado es ingles.

## Casos de uso

- Cribado de electrolitos para baterias de estado solido: IonCast v5/v6 permite estimar conductividad ionica y energia de activacion de candidatos antes de sintetizarlos, reduciendo el numero de experimentos de laboratorio necesarios.
- Generacion de estructuras cristalinas candidatas: CrystaLLM produce archivos CIF a partir de formula quimica y grupo espacial, lo que sirve como punto de partida para estudios de estabilidad o calculos DFT posteriores.
- Prediccion de band gap en diseno de semiconductores: los checkpoints de CrystalFormer dedicados a band gap permiten filtrar compuestos con la ventana energetica deseada en fases tempranas del diseno.
- Relajacion estructural de alta precision: MACE-MP-0 medium en float64 se emplea para refinar geometrias CIF antes de calculos mas costosos, mientras que la variante small sirve para cribado masivo.
- Simulacion atomistica con potenciales fundacionales: CHGNet, M3GNet y MACE-MP-0 permiten calcular energias y fuerzas sin entrenar un potencial especifico para cada sistema, utiles en dinamica molecular y minimizacion de energia.
- Evaluacion de estabilidad termodinamica: la energia del casco convexo predicha por CrystalFormer ayuda a estimar si un compuesto es estable frente a la descomposicion en fases conocidas.
- Despliegue como servicio interno de investigacion: la arquitectura Docker aislada por familia permite levantar cada modelo en su propio contenedor con versiones de Python fijadas, evitando conflictos entre MatGL 2.x y 4.x, por ejemplo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio completo ocupa 0,8 GB, por lo que cada checkpoint individual es pequeno, pero no se detalla el consumo en memoria por modelo.
- GPU recomendadas: no disponible. Al tratarse de modelos pequenos (CrystaLLM small, MACE-MP-0 small/medium, GNN), es razonable esperar que funcionen en GPU consumer, pero el autor no publica requisitos especificos.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: `snapshot_download` de `huggingface_hub` y arquitectura multi-contenedor Docker (`docker-compose.models.yml`) con entornos Python aislados por familia. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndianMatter AI (suite) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (SaiSubodh/indianmatter-models) |
| CrystaLLM (original) | no disponible | no disponible | no disponible | no disponible en esta ficha | Repositorio independiente |
| CrystalFormer (original) | no disponible | no disponible | no disponible | no disponible en esta ficha | Repositorio independiente |
| CHGNet 0.3.0 (original) | no disponible | no disponible | no disponible | no disponible en esta ficha | Repositorio independiente |
| MACE-MP-0 (original) | no disponible | no disponible | no disponible | no disponible en esta ficha | Repositorio independiente |

La comparativa detallada con cifras no esta disponible en la informacion proporcionada. IndianMatter AI reempaqueta variantes de estos modelos con pesos ajustados y un pipeline propio (BFSY), pero no publica metricas que permitan comparar su rendimiento frente a los originales.

## Limitaciones y advertencias

- El repositorio no tiene descargas ni likes registrados, lo que indica un proyecto reciente o sin validacion externa publica.
- No se publican benchmarks ni metricas de rendimiento, por lo que no es posible verificar la calidad de las predicciones ni de los pesos ajustados.
- No se documenta el proceso de entrenamiento (datos, tokens, tecnicas de ajuste), lo que dificulta evaluar sesgos y generalizacion.
- El unico idioma declarado es ingles; no hay soporte multilingue.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), los modelos subyacentes reempaquetados (CrystaLLM, CrystalFormer, CHGNet, M3GNet, MACE, IonCast) pueden tener sus propias licencias que no se detallan en esta ficha; conviene verificar cada componente antes de uso comercial.
- Riesgo de alucinacion estructural: CrystaLLM genera CIF que pueden ser fisicamente invalidos o inestables; se requiere validacion posterior con potenciales o DFT.
- Las predicciones de propiedades son aproximaciones de modelos; no sustituyen calculos ab initio ni caracterizacion experimental.
- El despliegue requiere aislar dependencias por familia (MatGL 2.x frente a 4.x, por ejemplo), lo que anade complejidad operativa.
- No se especifican formatos de pesos ni cuantizaciones, lo que limita la portabilidad a entornos de inferencia estandar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SaiSubodh/indianmatter-models
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) asociados a este modelo.
