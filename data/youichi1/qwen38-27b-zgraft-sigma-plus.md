# Youichi1/qwen38-27b-zgraft-sigma-plus

## Resumen

Z-Graft Sigma+ es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario Youichi1 sobre el modelo base Qwen/Qwen3.8-27B. Se distribuye como repositorio PEFT con pesos en safetensors y una licencia Apache 2.0. El adaptador emplea un rango r=80 y un alpha de 160, lo que implica un factor de escala de 2 sobre las actualizaciones de bajo rango, una configuración habitual para adaptaciones de alta capacidad sobre modelos de gran tamano.

El modelo base declarado, Qwen3.8-27B, pertenece a la familia Qwen de Alibaba, aunque la informacion disponible en esta ficha no incluye detalles verificados sobre su arquitectura, contexto o datos de entrenamiento. El adaptador, por tanto, hereda las capacidades del modelo base y anade una especializacion cuyo proposito concreto no se detalla en la model card mas alla del nombre "Z-Graft Sigma+".

La relevancia de esta publicacion es limitada y debe interpretarse con cautela: cuenta con 65 descargas, ningun "like" y una model card practicamente vacia, sin descripcion de datos de entrenamiento, tareas objetivo ni evaluaciones. Es un artefacto de investigacion o experimentacion personal, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA con r=80, alpha=160; el base se declara como 27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del base; sin confirmar) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA con rango r=80 y alpha=160, lo que produce un escalado de 2.0 sobre las matrices de bajo rango. Esta configuracion es relativamente agresiva en comparacion con LoRA estandar (r=8 a r=16), lo que sugiere una adaptacion de alta capacidad, posiblemente orientada a un cambio de comportamiento sustancial mas que a un ajuste fino ligero. El repositorio ocupa 5.3 GB, coherente con un adaptador de rango elevado sobre un modelo de 27B.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el uso de RLHF o DPO, ni las tecnicas de optimizacion empleadas. La model card no documenta hiperparametros de entrenamiento, modulos objetivo del adaptador ni funcion de perdida. Tampoco se especifica que innovacion tecnica aporta el sufijo "Sigma+" ni el prefijo "Z-Graft".

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.8-27B, sin verificacion independiente.
- Codigo y matematicas: presumiblemente soportadas por el base, sin datos que lo confirmen para el adaptador.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Comportamiento especifico del adaptador: no documentado; se desconoce que tarea o dominio mejora.

## Casos de uso

- Experimentacion con PEFT: el adaptador puede cargarse sobre el base Qwen3.8-27B mediante la libreria `peft` para estudiar el efecto de un LoRA de rango alto (r=80, alpha=160) en el comportamiento del modelo.
- Investigacion de adaptaciones de alto rango: util para comparar el impacto de rangos elevados frente a LoRA estandar en tareas de ajuste fino, midiendo degradacion o mejora respecto al base.
- Reproduccion de experimentos: al ser un artefacto pequeno (5.3 GB) y con licencia Apache 2.0, permite reproducir el entrenamiento o servir como punto de partida para nuevos adaptadores.
- Prototipado interno: si el adaptador funciona correctamente, puede usarse en entornos controlados para probar flujos de generacion de texto sobre el base, siempre con validacion previa.
- Fine-tuning adicional: puede servir como inicializacion para un segundo ajuste sobre un dominio concreto, aprovechando su alta capacidad de rango.
- Evaluacion comparativa de adaptadores: util como referencia en estudios que comparen distintos LoRA sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade 5.3 GB sobre el modelo base de 27B. En precision FP16, el base requiere aproximadamente 54 GB, mas el adaptador, por lo que se necesitan GPUs de 80 GB (A100, H100) para inferencia sin cuantizar.
- Con cuantizacion 4-bit del base (no confirmada como compatible), el consumo podria reducirse a unos 15-20 GB, lo que permitiria ejecucion en una RTX 4090 (24 GB) o RTX 3090, aunque la cuantizacion del base no esta documentada.
- GPU recomendadas: A100 80 GB o H100 80 GB para FP16; RTX 4090 o A6000 para cuantizacion agresiva.
- Cabe en consumer GPU: solo con cuantizacion del base; no confirmado.
- Opciones de despliegue: `peft` + `transformers` para cargar el adaptador; vLLM y TGI no soportan adaptadores LoRA de forma universal y su compatibilidad con este artefacto no esta verificada. llama.cpp y Ollama requeririan conversion a GGUF del base y fusion del adaptador, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Z-Graft Sigma+ (este) | Adaptador LoRA sobre 27B | No disponible | Apache 2.0 | Hugging Face, 65 descargas |
| Qwen3.8-27B (base) | 27B | No disponible | No disponible | Hugging Face |
| LoRA estandar (r=8-16) sobre Qwen | Adaptador sobre 27B | Heredado del base | Segun autor | Amplia en el ecosistema PEFT |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Model card practicamente vacia: no documenta datos de entrenamiento, tarea objetivo, hiperparametros ni evaluaciones, lo que impide validar su calidad.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de que el adaptador mejore al base o no lo degrade.
- Sesgos desconocidos: al no documentarse el dataset, no pueden evaluarse sesgos de genero, raza, idioma o dominio.
- Riesgo de alucinacion: heredado del modelo base, sin mitigaciones documentadas.
- Limitaciones de contexto e idioma: no disponibles; dependen del base y no estan confirmadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener sus propias restricciones que deben verificarse por separado.
- Numero de descargas muy bajo (65) y cero interacciones: no hay senales de validacion por parte de la comunidad.
- El nombre "Z-Graft Sigma+" no se explica en la model card; se desconoce que significa y que aporta tecnicamente.
- No apto para produccion sin evaluacion previa exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Youichi1/qwen38-27b-zgraft-sigma-plus
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.8-27B
