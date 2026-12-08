# Rumiii/Qwen4-35B-A3B-Supervise

## Resumen

Qwen4-35B-A3B-Supervise es un modelo publicado en Hugging Face por el usuario Rumiii bajo licencia Apache 2.0. Por el identificador se deduce que se trata de una variante del modelo Qwen4 de Alibaba, con 35 mil millones de parametros totales y 3 mil millones de parametros activos, lo que corresponde a una arquitectura de mezcla de expertos (MoE). El sufijo "Supervise" sugiere un ajuste fino supervisado (SFT) sobre el modelo base.

La model card publicada es practicamente vacia: unicamente incluye la declaracion de licencia y una imagen de captura de pantalla, sin texto descriptivo, sin especificaciones tecnicas, sin datos de entrenamiento ni resultados de benchmarks. No se dispone de informacion sobre la composicion del dataset de ajuste, el numero de tokens de entrenamiento, la longitud de contexto soportada ni los idiomas cubiertos.

Dado que el repositorio no registra descargas ni interacciones y que la informacion publicada es minima, esta ficha se limita a documentar lo verificable y marca explicitamente como "no disponible" todo aquello que el autor no ha hecho publico. Cualquier dato sobre arquitectura interna, capacidades o rendimiento debe considerarse no confirmado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere transformer MoE, sin confirmar) |
| Parametros totales | 35B (inferido del identificador, no confirmado en la model card) |
| Parametros activos | 3B (inferido del identificador, no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. El identificador "Qwen4-35B-A3B" sigue el patron de nomenclatura habitual de los modelos MoE de la familia Qwen, donde "35B" indica parametros totales y "A3B" indica 3 mil millones de parametros activos por token. El sufijo "Supervise" apunta a un ajuste fino supervisado sobre el modelo base, pero el autor no detalla la composicion del dataset, el volumen de tokens, ni si se aplicaron tecnicas adicionales como DPO o RLHF.

Tampoco se especifican innovaciones tecnicas como decodificacion especulativa, atencion lineal o estrategias de enrutamiento de expertos. Toda la informacion relativa al entrenamiento debe considerarse no disponible.

## Capacidades

- No se han documentado capacidades especificas en la model card.
- Por herencia del modelo base Qwen4 (no confirmado): generacion de texto, razonamiento, codigo y matematicas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Evaluacion de ajustes finos supervisados: el modelo puede emplearse como referencia para comparar el efecto del SFT sobre el modelo base Qwen4, siempre que se valide primero su calidad real con un conjunto de pruebas propio.
- Experimentacion en entornos de investigacion: util para estudiar el comportamiento de un MoE de 35B con 3B activos en tareas controladas de laboratorio, dado su bajo coste de inferencia relativo al total de parametros.
- Prototipado interno: al ser un modelo de pesos abiertos con licencia Apache 2.0, puede desplegarse en infraestructura propia para pruebas de concepto sin restricciones de licencia comercial.
- Generacion de texto en pipelines experimentales: integrable mediante frameworks de inferencia estandar una vez verificada la compatibilidad de los pesos y el tokenizador.
- Fine-tuning adicional: la licencia Apache 2.0 permite reutilizar los pesos como punto de partida para ajustes propios, sujeto a la verificacion de que los pesos publicados son completos y funcionales.
- Benchmarking de modelos MoE espanoles o multilingues: puede servir como linea base en estudios comparativos, aunque la ausencia de datos de evaluacion publicados limita su valor como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo de 35B en precision completa (FP16), se requeririan aproximadamente 70 GB de VRAM; en cuantizacion de 4 bits, alrededor de 18-20 GB, aunque estos calculos no estan confirmados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; dependeria del formato de pesos publicado, que no se especifica.
- Opciones de despliegue: no disponible; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Datos publicados |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Supervise (Rumiii) | 35B (inferido) | 3B (inferido) | no disponible | Apache 2.0 | Minimos |
| Qwen3-30B-A3B | 30B | 3B | 128K (segun model card oficial) | Apache 2.0 | Extensos |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | Extensos |

La comparativa se ofrece solo como referencia de categoria; no se dispone de datos de rendimiento del modelo de Rumiii que permitan una comparacion cuantitativa real.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, evaluacion ni uso previsto.
- Cero descargas y cero interacciones en Hugging Face en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- Riesgo elevado de alucinacion y de comportamiento impredecible al no existir evaluacion publicada del ajuste supervisado.
- Sesgos desconocidos: al no documentarse la composicion del dataset de SFT, no es posible evaluar sesgos de genero, etnia, idioma o dominio.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado en castellano.
- El identificador hace referencia a "Qwen4", una familia que no esta confirmada como publicada por Alibaba en la informacion disponible; conviene verificar la procedencia real de los pesos antes de usarlos en produccion.
- Aunque la licencia es Apache 2.0, la falta de documentacion sobre el modelo base y el proceso de ajuste impide descartar obligaciones adicionales derivadas de los pesos originales.
- No apto para produccion sin una evaluacion interna exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/Rumiii/Qwen4-35B-A3B-Supervise
