# nerun/Nemotron-3.5-Bolt-E4B-MTP-Drafter-GGUF

## Resumen

Nemotron-3.5-Bolt-E4B-MTP-Drafter-GGUF es la versión cuantizada en formato GGUF del modelo hyukudan/Nemotron-3.5-Bolt-E4B-MTP-Drafter, un modelo "drafter" (borrador) diseñado específicamente para decodificación especulativa. No es un modelo de propósito general, sino un componente auxiliar que propone tokens candidatos que un modelo mayor verifica después, acelerando la generación sin alterar la distribución de salida del modelo principal.

El autor de esta conversión es el usuario nerun, que publica el artefacto como cuantización del modelo base de hyukudan. El repo ocupa 1,1 GB y la model card es extremadamente escueta: el propio autor indica que sigue en fase de pruebas del mecanismo MTP (multi-token prediction) y que "no hay nada más que decir por ahora". Los tags apuntan a un linaje que mezcla referencias a Gemma 4 y Nemotron, lo que sugiere una arquitectura derivada de la familia Nemotron con capacidad de predicción multi-token.

La relevancia de este artefacto es acotada pero concreta: proporciona pesos GGUF listos para integrarse en pipelines de decodificación especulativa con llama.cpp u otros runtimes compatibles, en ocho idiomas (inglés, español, japonés, chino, francés, alemán, italiano y portugués) y bajo licencia Apache 2.0. Al no disponer de documentación técnica publicada, muchos parámetros deben considerarse no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo drafter para decodificacion especulativa; tags indican MTP y linaje Gemma 4 / Nemotron) |
| Parametros totales | no disponible (la nomenclatura "E4B" sugiere 4B efectivos, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF; el repo pesa 1,1 GB en total) |
| Idiomas soportados | en, es, ja, zh, fr, de, it, pt |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna. Por los tags y el nombre, se trata de un modelo drafter orientado a prediccion multi-token (MTP) dentro de un esquema de decodificacion especulativa: el modelo genera varios tokens candidatos por paso y un modelo verificador los acepta o rechaza. El tag "gemma4" y el nombre "Nemotron-3.5-Bolt" apuntan a un linaje hibrido, pero no se confirma si la arquitectura es un transformer denso, un MoE o una variante derivada de Gemma 4.

No se han publicado datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio mecanismo MTP. El autor declara explicitamente que sigue probando el modelo, por lo que la informacion de entrenamiento debe considerarse no disponible.

## Capacidades

- Generacion de texto como drafter: propone tokens candidatos para acelerar la decodificacion especulativa de un modelo verificador mayor.
- Prediccion multi-token (MTP): capacidad declarada en el nombre y los tags del modelo.
- Multilingue en ocho idiomas: ingles, espanol, japones, chino, frances, aleman, italiano y portugues.
- Integracion en pipelines GGUF: compatible con runtimes que soporten decodificacion especulativa sobre formato GGUF.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Aceleracion de inferencia en produccion: usar el modelo como drafter junto a un modelo verificador mayor para reducir la latencia por token en servicios de generacion de texto, siempre que el runtime soporte decodificacion especulativa.
- Despliegue en llama.cpp: cargar los pesos GGUF en llama.cpp con soporte de draft model para acelerar la generacion en CPU o GPU con memoria limitada.
- Servicios multilingues: al cubrir ocho idiomas, puede actuar como drafter en aplicaciones de atencion al cliente o traduccion que operen en esos idiomas.
- Prototipado de investigacion: util para experimentar con MTP y decodificacion especulativa en entornos academicos, dado su tamano reducido (1,1 GB) y licencia permisiva.
- Reduccion de coste en GPU consumer: al ser un modelo pequeno en GGUF, permite montar un esquema drafter-verificador en hardware de gama media sin infraestructura dedicada.
- Evaluacion comparativa de drafters: sirve como referencia para medir tasas de aceptacion y speedup frente a otros drafters en benchmarks internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que sigue probando el mecanismo MTP y no aporta metricas de tasa de aceptacion, speedup ni evaluaciones de calidad.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repo completo pesa 1,1 GB, por lo que la inferencia en GGUF deberia caber en GPUs consumer con 4-8 GB de VRAM junto al modelo verificador.
- GPU recomendadas: no disponibles; por tamano, deberia funcionar en RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter (A100, H100) sin problema.
- GPU consumer: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM libre, aunque no esta confirmado.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF y decodificacion especulativa; no se confirma soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con otros drafters.

## Limitaciones y advertencias

- Model card practicamente vacia: el autor no documenta arquitectura, entrenamiento ni evaluaciones, lo que impide validar su calidad.
- Estado de pruebas: el propio autor indica que sigue testeando el MTP, por lo que el artefacto no debe considerarse estable para produccion.
- Sin benchmarks: no hay evidencia publicada de tasa de aceptacion ni de speedup real.
- Uso restringido como drafter: no esta pensado como modelo de generacion autonoma; su valor depende de un modelo verificador compatible.
- Riesgo de alucinacion: no evaluado; al ser un drafter, los tokens propuestos se filtran por el verificador, pero no hay datos sobre su comportamiento.
- Idiomas: se declaran ocho, pero no hay evaluacion de calidad por idioma.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin datos de sesgos: no se ha publicado ninguna evaluacion de sesgo o seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/Nemotron-3.5-Bolt-E4B-MTP-Drafter-GGUF
- Modelo base: https://huggingface.co/hyukudan/Nemotron-3.5-Bolt-E4B-MTP-Drafter
