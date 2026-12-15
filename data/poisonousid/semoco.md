# poisonousID/SeMoCo

## Resumen

SeMoCo (Semantic Motion Tokens with Body-Structured Flow Matching) es un modelo de generacion de movimiento humano a partir de texto desarrollado por el grupo OMEGA-i. Combina un codec de movimiento supervisado semanticamente con flow matching estructurado por partes del cuerpo: un modelo autorregresivo predice una secuencia de codigos semanticos a partir del texto y un flujo condicional genera caracteristicas cinematicas continuas para raiz, torso y extremidades, que se decodifican conjuntamente en movimiento.

El repositorio publica checkpoints preentrenados para dos conjuntos de datos: HumanML3D y Ω-MotionVerse. El modelo no es un LLM ni un modelo de lenguaje multimodal, sino un sistema especializado de text-to-motion con arquitectura hibrida autorregresiva mas flow matching.

Su relevancia radica en los resultados reportados en los benchmarks de generacion de movimiento: FID de 0,0327 en HumanML3D y 0,01238 en Ω-MotionVerse, con metricas de recuperacion R@1 de 0,5561 y 0,7325 respectivamente. La licencia Apache-2.0 facilita su uso comercial e investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: codec de movimiento + modelo autorregresivo de codigos semanticos + flow matching condicional estructurado por partes del cuerpo (raiz, torso, extremidades) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrada textual en ingles presumiblemente, no confirmado) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt) y NumPy (.npz para estadisticas de normalizacion) |

## Arquitectura y entrenamiento

SeMoCo acopla dos componentes principales. Primero, un codec de movimiento con supervision semantica que discretiza el movimiento en tokens semanticos. Segundo, un modelo autorregresivo que, dado un texto codificado por un sentence encoder congelado, predice la secuencia de codigos semanticos. A continuacion, un modulo de flow matching condicional genera caracteristicas cinematicas continuas descompuestas en seis partes del cuerpo (raiz, torso y extremidades), que junto con los codigos semanticos se decodifican en la secuencia de movimiento final.

El repositorio incluye checkpoints separados para el codec (`tokenizer.pt`), el modelo semantico autorregresivo (`semantic_ar.pt`), el flujo de seis partes (`flow.pt`), el text encoder congelado (`text_encoder.pt`) y estadisticas de normalizacion para caracteristicas latentes y features de Guo/UMR499. Para Ω-MotionVerse se incluye ademas un backbone temporal preentrenado (`temporal_parent40k.pt`) y un evaluador V2 con estadisticas a 30 Hz. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de movimiento humano 3D a partir de descripciones textuales (text-to-motion).
- Prediccion autorregresiva de tokens semanticos de movimiento.
- Generacion de caracteristicas cinematicas continuas mediante flow matching condicional.
- Descomposicion estructurada del movimiento por partes del cuerpo (raiz, torso, extremidades).
- Soporte para dos dominios de datos: HumanML3D y Ω-MotionVerse.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling, agentes ni razonamiento multi-paso, al no ser un LLM.

## Casos de uso

- Animacion de personajes en videojuegos: el modelo genera secuencias de movimiento a partir de prompts textuales, integrable en pipelines de animacion procedural para reducir el coste de captura de movimiento.
- Produccion audiovisual y previsualizacion: generacion rapida de movimientos de referencia para storyboards o previsualizaciones animadas antes de la captura final.
- Robotica y simulacion: generacion de trayectorias de movimiento humano de referencia para entrenamiento de politicas de imitacion en entornos simulados.
- Investigacion en generacion de movimiento: linea base reproducible con codigo y checkpoints publicos para comparar metodos de text-to-motion sobre HumanML3D y Ω-MotionVerse.
- Realidad virtual y avatares: animacion de avatares controlados por texto en aplicaciones de RV o entornos interactivos.
- Entrenamiento deportivo y rehabilitacion (prototipado): generacion de demostraciones de movimiento para analisis biomecanico o sistemas de asistencia, sujeto a validacion adicional.

## Benchmarks y rendimiento

| Dataset | FID | R@1 | R@2 | R@3 | MM-Dist |
|---|---:|---:|---:|---:|---:|
| HumanML3D | 0,0327 | 0,5561 | 0,7473 | 0,8365 | 2,750 |
| Ω-MotionVerse | 0,01238 | 0,7325 | 0,8143 | 0,8446 | 0,963 |

HumanML3D reporta la media de 20 repeticiones con el checkpoint fijo. Ω-MotionVerse corresponde a una evaluacion sobre el conjunto de test completo. No se proporcionan comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 10,6 GB, por lo que se recomienda al menos 12-16 GB de VRAM para cargar todos los checkpoints en inferencia.
- GPU recomendadas: no disponible de forma explicita; por tamano del repositorio, una RTX 4090 (24 GB) o GPUs de datacenter (A100, H100) son adecuadas.
- Compatibilidad con GPU de consumo: probable en GPUs con 16 GB o mas de VRAM, aunque no confirmado por el autor.
- Opciones de despliegue: inferencia via el repositorio de codigo oficial (`semoco-encode-text` y `semoco-generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Se trata de un modelo especializado de text-to-motion y no de un LLM, por lo que las comparativas habituales de modelos de lenguaje no aplican.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones.
- Sesgos conocidos: no disponible; al entrenarse sobre HumanML3D y Ω-MotionVerse, heredara los sesgos de dichos datasets (distribucion de movimientos, demografia de los sujetos).
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero si puede generar movimientos fisicamente improbables o poco fieles al prompt.
- Limitaciones de idioma: no confirmado; el text encoder congelado probablemente este entrenado en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los datasets subyacentes (HumanML3D y Ω-MotionVerse) antes de uso comercial.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado recientemente, por lo que la validacion comunitaria es practicamente inexistente. Se recomienda evaluar exhaustivamente antes de desplegar en produccion.
- El aviso de la model card indica que el contenido citado son datos del autor y no instrucciones; el uso debe basarse en la documentacion oficial del repositorio de codigo.

## Enlaces

- Hugging Face: https://huggingface.co/poisonousID/SeMoCo
- Codigo (GitHub): https://github.com/OMEGA-i/SeMoCo
- arXiv: https://arxiv.org/abs/2608.24334
- Project page: https://omega-i.github.io/SeMoCo-Page/
