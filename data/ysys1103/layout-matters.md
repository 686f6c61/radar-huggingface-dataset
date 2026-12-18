# YSYS1103/layout-matters

## Resumen

Layout Matters es un conjunto de modelos de investigacion para reconstruccion de humanos vestidos a partir de nubes de puntos, desarrollado por YSYS1103 como parte del articulo *Layout Matters: Controlled Evaluation and Continuous-Surface Training for Point-Based Clothed Humans*. El repositorio publica un modelo por cada uno de los cinco sujetos de ReSynth incluidos en el estudio (anna, beatrice, christine, felice y janett), entrenados con la configuracion B3 del articulo: entrenamiento sobre superficie continua, perdida punto a punto y una cabeza de incertidumbre, semilla 0 y epoca 400.

No es un modelo de lenguaje: se trata de un sistema de aprendizaje profundo basado en U-Nets y un MLP compartido que opera sobre 50.000 puntos de una plantilla nativa y genera avatares humanos con ropa. Su relevancia es metodologica: propone una evaluacion controlada del efecto del layout de puntos y un esquema de entrenamiento sobre superficie continua para avatares basados en puntos, un area donde la mayoria de los trabajos comparan resultados sin aislar factores de diseno.

El repositorio ocupa 0,4 GB y contiene, por sujeto, los pesos de red (`checkpoint-400.pt`), las caracteristicas geometricas aprendibles de los puntos de plantilla (`geom-feats-400.pt`) y la plantilla vestida derivada de los pasos 1-2 de FITE (`<subject>_clothed_template.npz`). La licencia es `resynth-derived-research-only`, restringida a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Nets y MLP compartido con cabeza de incertidumbre, operando sobre nubes de puntos (50.000 puntos de plantilla nativa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D / nubes de puntos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo no linguistico) |
| Licencia | resynth-derived-research-only (uso solo para investigacion no comercial, sujeta a los terminos de ReSynth) |
| Formato de pesos | PyTorch (`.pt`) y NumPy (`.npz` para plantillas) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de avatar basado en puntos: parte de una plantilla vestida de 50.000 puntos nativos obtenida en los pasos 1-2 de FITE y aprende caracteristicas geometricas por punto junto con una red de deformacion compuesta por U-Nets y un MLP compartido. La variante publicada corresponde a la configuracion B3 del articulo, que combina entrenamiento sobre superficie continua, una perdida punto a punto y una cabeza de incertidumbre que pondera la contribucion de cada punto durante el aprendizaje.

Cada sujeto se entrena de forma independiente (un modelo por outfit de ReSynth) durante 400 epocas con semilla 0. El articulo se plantea como una evaluacion controlada del impacto del layout de puntos, de modo que la comparacion entre configuraciones aisla el efecto de cada componente (superficie continua, perdida punto a punto, cabeza de incertidumbre). No se dispone de datos sobre el numero de tokens, composicion del dataset ni uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconstruccion de humanos vestidos como avatares a partir de nubes de puntos.
- Prediccion de deformaciones sobre una plantilla de 50.000 puntos nativos.
- Estimacion de incertidumbre por punto mediante la cabeza dedicada.
- Exportacion y evaluacion de avatares mediante los scripts del repositorio de codigo (pasos 4-5 del README del codigo).
- Renderizado de posmaps de test con `step3_point_avatar.render_posmaps_p3d` (requiere los datos de ReSynth).
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Investigacion en avatares 3D basados en puntos: reproducir la configuracion B3 del articulo sobre los cinco sujetos de ReSynth para comparar con otras variantes de layout o de funcion de perdida.
- Evaluacion controlada de componentes: usar los modelos publicados como referencia fija (semilla 0, epoca 400) al ablacionar la cabeza de incertidumbre o la perdida punto a punto.
- Generacion de avatares vestidos a partir de plantillas: desplegar el pipeline de inferencia (`final_infer_b`) para exportar mallas o nubes de puntos deformadas de un sujeto concreto.
- Analisis de incertidumbre geometrica: estudiar que regiones del cuerpo y de la ropa concentran mayor incertidumbre en la prediccion, util para diagnosticar fallos de reconstruccion.
- Docencia y formacion en vision 3D: el repositorio incluye pesos, plantillas y checksums, lo que permite montar practicas reproducibles sobre entrenamiento de avatares por puntos.
- Base para extensiones: reutilizar las caracteristicas geometricas aprendibles (`geom-feats-400.pt`) y las U-Nets como inicializacion en nuevos sujetos o datasets derivados de ReSynth, siempre dentro del marco de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,4 GB en total (cinco sujetos con pesos, caracteristicas y plantillas), por lo que el modelo individual es pequeno y cabe con holgura en GPU de consumo, aunque no se especifica el pico de memoria.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio; no se indica modelo concreto.
- Opciones de despliegue: no hay soporte de vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). El despliegue se realiza ejecutando el codigo del repositorio de GitHub con PyTorch y los datos de ReSynth.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados numericos frente a alternativas.

## Limitaciones y advertencias

- Licencia restrictiva: `resynth-derived-research-only`; los modelos y las plantillas derivan del dataset ReSynth y solo se permiten para investigacion no comercial, sujetos a los terminos de licencia de ReSynth. El codigo del repositorio asociado es MIT, pero los pesos no.
- Un modelo por sujeto: no existe un modelo general; cada carpeta cubre un unico outfit de ReSynth, lo que limita la generalizacion a nuevos sujetos sin reentrenar.
- Dependencia de datos externos: la inferencia y la evaluacion requieren los datos de ReSynth y el repositorio de codigo; sin ellos los pesos no son utilizables.
- Riesgo de artefactos geometricos: al operar sobre plantillas de 50.000 puntos y predecir deformaciones, los errores se concentran en zonas de ropa con pliegues o topologia compleja; la cabeza de incertidumbre ayuda a detectarlos, pero no los elimina.
- Sin datos de benchmarks: no hay metricas publicadas en la informacion disponible para valorar la calidad frente a alternativas.
- Sesgos: no disponible; no se documenta la composicion demografica de los sujetos de ReSynth ni posibles sesgos asociados.
- No apto para uso en produccion comercial ni para aplicaciones de identidad o biometria sin revisar los terminos de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/YSYS1103/layout-matters
- Codigo: https://github.com/YSong-Best/layout-matters
- Articulo: *Layout Matters: Controlled Evaluation and Continuous-Surface Training for Point-Based Clothed Humans* (referenciado en la model card; sin URL directa en la informacion disponible)
