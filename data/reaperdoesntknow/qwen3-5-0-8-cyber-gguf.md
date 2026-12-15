# reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF

## Resumen

Qwen3.5-0.8-Cyber-GGUF es un repositorio de cuantizaciones GGUF derivado del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario reaperdoesntknow dentro de su colección CIx de modelos orientados a ciberseguridad. El modelo base es un transformer denso de aproximadamente 752 millones de parámetros de pesos completos según los metadatos del Hub, pensado para inferencia en el borde (edge) y en entornos con recursos limitados.

El repositorio ofrece una escalera de cuantizaciones que va desde BF16 (1,52 GB) hasta Q2_K_L (484 MB), lo que permite ejecutar el modelo en CPU, portátiles modestos o GPUs de gama baja. Incluye además un artefacto mmproj en BF16 (207 MB) y configuración con componentes de visión, aunque el propio autor advierte de que la ruta multimodal no ha sido validada de extremo a extremo.

Su relevancia actual radica en la combinación de licencia Apache-2.0, formato GGUF listo para llama.cpp y Ollama, y un tamaño que cabe en memoria de sistemas sin GPU dedicada. La etiqueta "Cyber" debe interpretarse como nombre de variante del repositorio, no como una capacidad verificada: la model card no documenta el dataset de ajuste fino ni publica resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-0.8B; detalles de capas y atención no disponibles) |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, Q2_K_L; mmproj en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); artefacto mmproj BF16 para visión |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-0.8B, un transformer denso de la familia Qwen3.5 con aproximadamente 752 millones de parámetros. La conversión a GGUF se realizó con herramientas de Unsloth y llama.cpp, según registra la model card. No se dispone de información pública sobre el número de capas, cabezales de atención, dimensión de embeddings ni mecanismos de atención específicos del modelo base en la documentación revisada.

No hay datos publicados sobre el dataset de ajuste fino, la receta de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documenta ninguna innovación técnica particular atribuible a esta variante "Cyber". El repositorio incluye un archivo mmproj BF16 y configuración con componentes de visión, lo que indica la presencia de un proyector multimodal, pero no confirma que la ruta de entrada de imágenes haya sido validada para esta release.

## Capacidades

- Generación de texto conversacional en formato GGUF, compatible con llama.cpp y Ollama.
- Soporte de plantillas de chat mediante la opción `--jinja` en llama.cpp.
- Capacidad multimodal potencial (entrada de imágenes) mediante el artefacto mmproj incluido, pendiente de verificación local por parte del usuario.
- Ejecución en CPU y en entornos con memoria restringida gracias a las cuantizaciones de bajo peso (Q4_K_M, Q2_K_L).
- Reproducibilidad de comparativas entre niveles de cuantización (BF16 frente a Q8_0, Q6_K, Q4_K_M y Q2_K_L).
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documentan capacidades específicas de tool calling, agentes, razonamiento multi-paso ni modo thinking en la información disponible.

## Casos de uso

- Prototipado local en portátiles sin GPU: con la variante Q4_K_M (529 MB) el modelo puede ejecutarse en CPU mediante llama.cpp u Ollama para experimentar con generación de texto conversacional sin necesidad de hardware dedicado.
- Comparativa reproducible de cuantizaciones: el repositorio incluye cinco niveles de cuantización del mismo modelo base, lo que permite medir empíricamente la degradación de calidad frente al ahorro de memoria en un entorno controlado.
- Inferencia en dispositivos de borde: la variante Q2_K_L (484 MB) cabe en sistemas embebidos o contenedores con límites estrictos de RAM, aunque con mayor pérdida de calidad esperada.
- Evaluación de la ruta multimodal: el archivo mmproj BF16 permite probar localmente la entrada de imágenes y verificar si el pipeline de visión funciona de extremo a extremo antes de integrarlo en una aplicación.
- Generación de texto en pipelines de CI/CD ligeros: al ser un GGUF compatible con llama.cpp, puede integrarse en scripts de automatización para tareas de texto auxiliares (resúmenes, clasificación simple) sin depender de APIs externas.
- Base para ajuste fino posterior: al estar bajo licencia Apache-2.0 y derivar de un modelo pequeño, sirve como punto de partida para experimentos de fine-tuning en tareas específicas antes de cuantizar de nuevo a GGUF.
- Experimentación educativa con modelos de lenguaje: su tamaño reducido y su disponibilidad en múltiples cuantizaciones lo hacen adecuado para demostraciones de inferencia local en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay resultados de evaluación ni líneas base de comparación en el repositorio.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según la variante:
  - BF16: aproximadamente 1,52 GB de pesos; requiere alrededor de 2 GB de memoria total con overhead.
  - Q8_0: 812 MB de pesos; aproximadamente 1 GB de memoria total.
  - Q6_K: 630 MB de pesos; aproximadamente 800 MB de memoria total.
  - Q4_K_M: 529 MB de pesos; aproximadamente 700 MB de memoria total (punto de partida recomendado por el autor).
  - Q2_K_L: 484 MB de pesos; aproximadamente 650 MB de memoria total, con mayor pérdida de calidad esperada.
  - mmproj BF16: 207 MB adicionales si se usa la ruta multimodal.
- GPU recomendadas: al tratarse de un modelo de menos de 1.000 millones de parámetros, puede ejecutarse en GPUs consumer como RTX 3060, RTX 4060 o superiores con holgura; también en A100, H100 o L4 si se despliega en servidor, aunque el modelo no aprovecharía su capacidad.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM para las variantes cuantizadas, y con al menos 2 GB para BF16.
- Opciones de despliegue: llama.cpp (`llama-cli -hf reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF:Q4_K_M --jinja`), Ollama (`ollama run hf.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF:Q4_K_M`). No se documentan otras opciones como vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8-Cyber-GGUF | 752 M | No disponible | Apache-2.0 | GGUF | Variante cuantizada de Qwen3.5-0.8B con 5 niveles de cuantización y mmproj |
| Qwen/Qwen3.5-0.8B (base) | 752 M | No disponible | Apache-2.0 | Safetensors (presumible) | Modelo original del que deriva; sin cuantizaciones GGUF publicadas en este repositorio |
| Otros modelos GGUF de <1B | No disponible | No disponible | Variable | GGUF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo base de Qwen, es previsible que herede sesgos del corpus de entrenamiento original, pero no se han publicado análisis al respecto.
- Riesgo de alucinación: la model card advierte explícitamente de que las salidas pueden ser incorrectas, incompletas, sesgadas o inseguras.
- Limitaciones de contexto o idioma: no se documentan la longitud de contexto ni los idiomas soportados; no debe asumirse cobertura multilingüe sin verificación.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin restricciones copyleft, pero el autor no ofrece garantías sobre el modelo.
- La etiqueta "Cyber" no implica capacidades de ciberseguridad verificadas; es el nombre de la variante del repositorio.
- La ruta multimodal (mmproj) no ha sido validada de extremo a extremo; debe probarse localmente antes de depender de ella.
- La cuantización reduce el uso de memoria pero puede alterar la calidad de las salidas; la variante Q2_K_L es la más agresiva y la que mayor degradación presenta.
- No debe utilizarse el modelo como fuente autoritativa para decisiones de seguridad, legales, médicas u operativas.
- El dataset de ajuste fino y la receta de entrenamiento no están documentados en los archivos públicos revisados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Colección CIx de modelos de ciberseguridad: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
