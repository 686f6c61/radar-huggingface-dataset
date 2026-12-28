# reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF

## Resumen
Qwen3.5-0.8-Cyber-GGUF es una conversión cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario reaperdoesntknow dentro de su colección CIx de modelos orientados a ciberseguridad. El repositorio ofrece una escalera de cuantizaciones (BF16, Q8_0, Q6_K, Q4_K_M y Q2_K_L) pensada para inferencia local en entornos con recursos limitados, además de un artefacto proyector multimodal BF16 (mmproj). El modelo base cuenta con 752.393.024 parámetros de pesos según los metadatos del Hub, lo que lo sitúa en la categoría de modelos compactos de tipo edge.

Su relevancia radica en que permite ejecutar un modelo de la familia Qwen 3.5 en CPU o GPU de gama baja mediante llama.cpp u Ollama, con tamaños que van desde los 484 MB del Q2_K_L hasta los 1,52 GB del BF16. El etiquetado "Cyber" debe interpretarse como el nombre de la variante del repositorio, ya que la propia model card advierte que no se documenta el dataset de ajuste fino ni se publican resultados de evaluación que respalden una capacidad específica en ciberseguridad. Licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; la model card no detalla la arquitectura interna) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, Q2_K_L |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); incluye proyector multimodal BF16 en mmproj |

Tamaños aproximados de cada variante publicados en la model card:

| Variante | Tamano aproximado | Uso previsto |
|---|---|---|
| BF16 | 1,52 GB | Referencia de mayor fidelidad |
| Q8_0 | 812 MB | Inferencia local de alta calidad |
| Q6_K | 630 MB | Opcion de alta calidad con menor huella |
| Q4_K_M | 529 MB | Punto de partida recomendado en relacion tamano/calidad |
| Q2_K_L | 484 MB | Huella minima; mayor perdida de calidad esperada |
| BF16-mmproj | 207 MB | Artefacto proyector multimodal (ver advertencias) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.5-0.8B más alla de su pertenencia a la familia Qwen 3.5 con 752.393.024 parametros de pesos. El repositorio se limita a documentar la conversion a GGUF y la generacion de la escalera de cuantizaciones, indicando que las herramientas de conversion registradas son Unsloth y llama.cpp. No se publica informacion sobre el dataset de ajuste fino, la composicion de los datos de entrenamiento, el numero de tokens empleados ni si hubo fases de RLHF o DPO.

Respecto a innovaciones tecnicas, la unica que se puede constatar es la propia cuantizacion en multiples niveles (de Q8_0 a Q2_K_L) para permitir operar desde 484 MB en entornos muy restringidos. La model card menciona que la configuracion incluye componentes de vision y un archivo mmproj BF16, pero advierte explicitamente que la existencia del proyector no implica que la ruta multimodal extremo a extremo haya sido validada en esta release.

## Capacidades
- Generacion de texto autoregresiva en tareas conversacionales, segun los tags del repositorio ("conversational", "text-generation").
- Ejecucion en llama.cpp y Ollama mediante comandos documentados por el autor.
- Compatibilidad con endpoints (tag "endpoints_compatible" del Hub), lo que facilita su integracion como servicio de inferencia.
- Soporte potencial de entrada de imagen: la configuracion incluye componentes de vision y el repositorio aporta un proyector BF16 mmproj, aunque la model card exige verificar localmente la ruta multimodal antes de depender de ella.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento, codigo, matematicas, tool calling, function calling y agentes: no documentados en la informacion proporcionada.

## Casos de uso
- Prototipado local en CPU: el archivo Q2_K_L (484 MB) o Q4_K_M (529 MB) permite ejecutar el modelo en portatiles y máquinas sin GPU dedicada para validar flujos conversacionales basicos antes de invertir en infraestructura.
- Comparacion reproducible de cuantizaciones: al ofrecer cinco niveles (BF16, Q8_0, Q6_K, Q4_K_M, Q2_K_L) sobre el mismo modelo base, el repositorio sirve para medir cómo cambian las salidas y el uso de memoria según el nivel de cuantizacion.
- Integracion rapid(r) mediante Ollama: la model card incluye el comando `ollama run hf.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF:Q4_K_M`, lo que permite desplegar el modelo como servicio conversacional en un contenedor o portátil sin configuración adicional.
- Servicio de inferencia detrás de endpoints compatibles: el tag "endpoints_compatible" facilita exponer el modelo con una API compatible con chats de tipo alternativo, útil para demos o pruebas internas.
- Experimentacion tipo edge: con un modelo de 752 millones de parametros y cuantizaciones de entre 484 MB y 812 MB, encaja en dispositivos con memoria limitada para tareas de generación de texto ligera.
- Desarrollo de aplicaciones de ciberseguridad en fase experimental: el repositorio pertenece a la colección CIx Cybersecurity Models, por lo que puede usarse como base de pruebas para flujos relacionados con seguridad, siempre que se verifiquen resultados de forma independiente, dado que no hay evaluaciones publicadas.
- Exploración de entrada multimodal previa validación: el archivo mmproj BF16 permite experimentar con entrada de imágenes en llama.cpp después de comprobar manualmente que la ruta funciona en el entorno del usuario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica de forma explícita que el repositorio no incluye resultados de evaluación ni líneas base de comparación.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como dato oficial. Como referencia de huella en disco/RAM, las variantes ocupan aproximadamente 484 MB (Q2_K_L), 529 MB (Q4_K_M), 630 MB (Q6_K), 812 MB (Q8_0) y 1,52 GB (BF16); la memoria en ejecución suele ser ligeramente superior a estos tamaños.
- GPU recomendadas: no se especifican en la model card. Por tamaño del modelo (752 millones de parámetros), cualquier GPU consumer con 2-4 GB de VRAM puede alojar cómodamente las cuantizaciones Q4_K_M y superiores; el modelo también está pensado para ejecución en CPU según el uso previsto declarado ("CPU- and memory-constrained prototyping").
- Cabe en GPU consumer: sí; el modelo está etiquetado como "edge" y el tamaño de los archivos cuantizados permite ejecutarlo en tarjetas de gama de entrada, aunque no se citan modelos concretos.
- Opciones de despliegue: llama.cpp (comando `llama-cli` documentado con la opción `--jinja`), Ollama y servicios compatibles con endpoints, según los tags del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF | 752.393.024 | no disponible | no publicado | Apache-2.0 | GGUF en Hugging Face (22.722 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 752.393.024 | no disponible | no disponible en esta informacion | Apache-2.0 (heredada) | Peso oficial en Hugging Face |
| Otros modelos compactos de la familia Qwen 3.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación que se puede establecer con datos de esta informacion es frente al modelo base Qwen/Qwen3.5-0.8B: el Cyborg replica los mismos parametros (752.393.024) y licencia Apache-2.0, pero anade la conversion a GGUF y una escalera de cuantizaciones orientada a inferencia local, junto con un proyector multimodal BF16. No se dispone de datos de rendimiento para afirmar diferencias de calidad entre ambos.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor. Como en cualquier modelo entrenado con datos web, son esperables sesgos; no hay evaluación publicada.
- Riesgo de alucinacion: la model card advierte que las salidas pueden ser incorrectas, incompletas, sesgadas o inseguras, y que el modelo no debe usarse como fuente autoritativa para decisiones de seguridad, legales, medicas u operativas.
- Limitaciones de contexto e idioma: no disponibles; los idiomas soportados no figuran en la información proporcionada y la longitud de contexto no está documentada.
- Restricciones de licencia: Apache-2.0, permite uso comercial y modificaciones con las obligaciones habituales de atribución y aviso.
- Ruta multimodal no verificada: la existencia del proyector mmproj BF16 no garantiza que la entrada de imagen funcione extremo a extremo; debe comprobarse en el entorno local antes de depender de ella.
- Evaluación ausente: el repositorio no publica benchmarks ni documenta el dataset de ajuste fino, por lo que la etiqueta "Cyber" no debe interpretarse como una capacidad verificada de ciberseguridad.
- Calidad tras cuantizacion: la cuantizacion reduce el uso de memoria pero puede alterar la calidad de las salidas; el Q2_K_L (484 MB) es la opción con mayor pérdida esperada.
- Recipe de entrenamiento y ajuste fino no documentados, lo que limita la trazabilidad de la variante.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion CIx Cybersecurity Models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
