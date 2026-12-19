# viaminds/frecuencia-cero-eco-web

## Resumen

Frecuencia Cero ECO Web es un repositorio de pesos cuantizados en formato GGUF publicado por el usuario viaminds, pensado para inferencia opcional directamente en el navegador mediante wllama y OPFS dentro del proyecto Frecuencia Cero / Zero Frequency. No es un modelo entrenado desde cero: el autor indica que los pesos derivan de Qwen2.5-0.5B-Instruct (variante ECO Lite) y Qwen2.5-1.5B-Instruct (variante ECO Standard), ambos de la familia Qwen2.5 de Alibaba, en cuantizacion Q4_K_M.

El repositorio contiene unicamente los ficheros GGUF: los datasets, adaptadores LoRA y cuadernos de entrenamiento permanecen privados segun la model card. La relevancia de esta publicacion es acotada: se trata de un espejo CDN para un caso de uso muy concreto (chat conversacional en navegador con modelos de menos de 2.000 millones de parametros), no de una nueva arquitectura ni de un modelo con benchmarks propios.

Los metadatos del Hub registran 494.032.768 parametros de pesos completos, tamano de repo de 1,4 GB, idiomas es y en, y cero descargas y cero likes en el momento de la consulta. No se declara pipeline ni licencia en la ficha del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Instruct; no se detalla configuracion propia) |
| Parametros totales | 494.032.768 (metadatos del Hub); la model card describe dos variantes: ECO Lite sobre Qwen2.5-0.5B-Instruct y ECO Standard sobre Qwen2.5-1.5B-Instruct |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico formato publicado) |
| Idiomas soportados | es, en |
| Licencia | no disponible |
| Formato de pesos | GGUF |

Ficheros publicados segun la model card:

| Variante | Fichero | Tamano | SHA-256 |
|---|---|---|---|
| ECO Lite (Qwen2.5-0.5B-Instruct) | eco-frecuencia-cero-0.5b-q4_k_m.gguf | ~379 MB | 371bb03c5a4645fd9ad615e6cc59f2931bf0397522c929fc055d71fd015e0a44 |
| ECO Standard (Qwen2.5-1.5B-Instruct) | eco-frecuencia-cero-1.5b-q4_k_m.gguf | ~940 MB | 628f61111c632e16795ed20ba34ef1ac0acc78a58b50b1d8818428785a08cd3d |

## Arquitectura y entrenamiento

La model card no documenta arquitectura propia ni proceso de entrenamiento: describe el repositorio como un espejo CDN publico que contiene exclusivamente pesos GGUF cuantizados para inferencia opcional en navegador (wllama + OPFS) dentro de Frecuencia Cero / Zero Frequency. Los pesos base corresponden, segun la propia tabla del autor, a Qwen2.5-0.5B-Instruct y Qwen2.5-1.5B-Instruct, modelos transformer decoder-only de la familia Qwen2.5.

No se especifica numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se indica que se haya aplicado un ajuste fino propio sobre los pesos base: el autor afirma que datasets, adaptadores LoRA y cuadernos de entrenamiento permanecen privados, por lo que no es posible verificar si los GGUF publicados incorporan modificaciones respecto a los pesos originales de Qwen2.5-Instruct. No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el tag `conversational` del Hub.
- Inferencia en navegador mediante wllama y almacenamiento OPFS, que es el proposito declarado del repositorio.
- Soporte de endpoints compatibles, segun el tag `endpoints_compatible`.
- Idiomas es y en declarados en metadatos y model card.
- Capacidades de codigo, matematicas, tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Chat conversacional en navegador sin backend: el modelo esta pensado para cargarse con wllama y persistirse en OPFS, de modo que la inferencia ocurre en el cliente y no requiere enviar prompts a un servidor. La variante Lite (~379 MB) es la adecuada para dispositivos con poca memoria.
- Asistente embebido en una aplicacion web de privacidad estricta: al ejecutarse en el navegador, los datos del usuario no salen del dispositivo, lo que encaja en escenarios con requisitos de residencia de datos.
- Prototipado rapido de interfaces conversacionales: permite validar flujos de chat multi-turno en espanol e ingles sin aprovisionar GPU ni infraestructura de serving.
- Demos educativas y talleres: el peso reducido de los GGUF facilita distribuirlos y ejecutarlos en aulas o entornos con hardware modesto.
- Filtrado o clasificacion ligera de texto en el cliente: con modelos de 0,5B a 1,5B en Q4_K_M se pueden hacer tareas de etiquetado simple o respuestas guiadas dentro de una pagina web.
- Fallback offline en aplicaciones PWA: el modelo puede actuar como respaldo cuando no hay conectividad, siempre que el navegador soporte las APIs necesarias y el usuario haya aceptado la descarga de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones propias ni comparativas con los modelos base de Qwen2.5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los ficheros, la variante Lite ocupa ~379 MB en disco y la Standard ~940 MB, cantidades que orientan el pico de memoria en CPU o GPU.
- GPU recomendadas: no disponibles. El caso de uso declarado es inferencia en navegador, no despliegue en GPU dedicada.
- Cabe en GPU de consumo: si, en principio cualquier GPU con al menos 1-2 GB de memoria libre podria cargar los pesos, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: wllama en navegador con OPFS (unico runtime mencionado por el autor). Al ser GGUF, tecnicamente podria cargarse con llama.cpp u otros runtimes compatibles, pero no esta documentado ni soportado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Frecuencia Cero ECO Web (este repo) | 494M en metadatos Hub; variantes basadas en 0.5B y 1.5B | no disponible | no disponible | no disponible | GGUF Q4_K_M en Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos base citados por el propio autor en la model card, ya que no hay datos de rendimiento ni de licencia del repositorio evaluado.

## Limitaciones y advertencias

- Licencia no declarada: la ficha del Hub no indica licencia, lo que impide determinar condiciones de uso comercial o redistribucion. Conviene consultar la licencia de los modelos base de Qwen2.5 antes de cualquier uso en produccion.
- Trazabilidad limitada: el autor no publica datasets, adaptadores LoRA ni cuadernos de entrenamiento, por lo que no se puede verificar que los pesos coincidan exactamente con Qwen2.5-Instruct ni que no incorporen ajustes no documentados.
- Contexto desconocido: no se especifica la longitud de contexto soportada, un dato critico para planificar conversaciones multi-turno.
- Riesgo de alucinacion: al tratarse de modelos de 0,5B y 1,5B parametros, la fiabilidad factica es inherentemente baja; no hay evaluaciones que la cuantifiquen.
- Sesgos: no se documentan analisis de sesgo; los modelos pequenos de la familia Qwen2.5 pueden reflejar sesgos de sus datos de entrenamiento originales.
- Idiomas: solo se declaran es y en; el rendimiento real en espanol no esta medido en la informacion disponible.
- Dependencia de APIs de navegador: el caso de uso principal requiere wllama y OPFS, con soporte variable segun navegador y dispositivo.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin senales de mantenimiento o comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/viaminds/frecuencia-cero-eco-web
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
