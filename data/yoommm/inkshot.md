# Yoommm/Inkshot

## Resumen

Inkshot es un proyecto de generación de cómics completos a partir de una historia en texto, ejecutado íntegramente en local. Lo publica el usuario Yoommm en Hugging Face bajo licencia MIT, con etiquetas de cómic, text-to-image, local y OpenVINO. No es un modelo único entrenado desde cero, sino un pipeline que orquesta un modelo de lenguaje (Ollama `qwen2.5:7b`) para escribir el guion y modelos de difusión (LCM Dreamshaper en CPU Intel o Dreamshaper XL Turbo en GPU Nvidia) para dibujar las viñetas.

El flujo declarado cubre la historia completa: divide la narración en páginas de 3 a 5 viñetas, diseña cada personaje una sola vez para mantener consistencia, genera las ilustraciones, rotula bocadillos y cartelas, y exporta el libro terminado (100-130 páginas) en PDF y CBZ. El objetivo es ofrecer una alternativa local y sin dependencia de servicios en la nube frente a herramientas de generación de cómic alojadas.

La relevancia actual reside en la combinación de modelos abiertos pequeños con motores de inferencia locales (Ollama y OpenVINO) para tareas creativas de extremo a extremo. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta, lo que indica un proyecto recién publicado y sin validación comunitaria todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline orquestado: LLM (Ollama `qwen2.5:7b`) para guion + modelos de difusión text-to-image (LCM Dreamshaper / Dreamshaper XL Turbo) para ilustración |
| Parametros totales | No disponible (depende de los modelos subyacentes: `qwen2.5:7b` tiene 7B; los modelos de difusión no se especifican) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (depende de Ollama y de los modelos de difusión cargados) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Distribución como `Inkshot.zip` con scripts de instalación y ejecución; los pesos de los modelos subyacentes se descargan aparte (Ollama y OpenVINO) |

## Arquitectura y entrenamiento

Inkshot no declara un entrenamiento propio. Es un sistema de orquestación que encadena varias etapas: un modelo de lenguaje (`qwen2.5:7b` servido por Ollama) redacta el guion página a página con 3-5 viñetas; un módulo de diseño de personajes fija la apariencia de cada personaje una sola vez; un modelo de difusión genera las imágenes; y una etapa de composición añade bocadillos, cartelas y maquetación. El resultado se exporta en PDF y CBZ.

El motor de dibujo depende del hardware: OpenVINO con LCM Dreamshaper sobre CPU Intel o Iris Xe, o Dreamshaper XL Turbo sobre GPU Nvidia. La instalación en Windows se realiza mediante `INSTALL_WINDOWS.bat` (instala paquetes de Python, el motor Intel OpenVINO, Ollama y descarga el modelo de escritura) y la ejecución con `RUN_WINDOWS.bat`, que abre la interfaz en el navegador. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de guiones de cómic a partir de una historia completa en texto.
- Segmentación automática en páginas de 3 a 5 viñetas.
- Diseño de personajes con consistencia entre páginas (diseño único por personaje).
- Generación de imágenes text-to-image mediante modelos de difusión.
- Rotulación de bocadillos y cartelas.
- Exportación del libro completo (100-130 páginas) en PDF y CBZ.
- Ejecución 100% local, sin servicios en la nube.
- Aceleración por hardware: OpenVINO en CPU Intel/Iris Xe y Dreamshaper XL Turbo en GPU Nvidia.
- Interfaz web local abierta en el navegador.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Creación de cómics completos a partir de relatos propios: el usuario pega una historia y el pipeline produce un libro de 100-130 páginas en PDF y CBZ, adecuado para autores independientes que quieran prototipar una obra sin servicios en la nube.
- Autoedición y fanzines: la exportación directa a PDF y CBZ permite publicar en plataformas de lectura digital o imprimir sin pasos intermedios de maquetación.
- Prototipado de guiones: el modelo de lenguaje (`qwen2.5:7b`) convierte una sinopsis en un guion paginado con 3-5 viñetas por página, útil para validar estructura narrativa antes de dibujar.
- Educación y talleres: al ejecutarse en local con OpenVINO en CPU Intel, puede usarse en aulas con portátiles sin GPU dedicada para enseñar narrativa visual y generación asistida.
- Generación de contenido en entornos con requisitos de privacidad: todo el proceso ocurre en el equipo del usuario, lo que evita enviar historias originales a APIs externas.
- Pruebas de consistencia de personajes: el diseño único por personaje permite evaluar técnicas de coherencia visual en pipelines de difusión locales.
- Integración en flujos de trabajo de escritura: el guion generado y las páginas exportadas pueden revisarse y editarse antes de la publicación final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El pipeline usa `qwen2.5:7b` (7B parámetros) más modelos de difusión; en GPU Nvidia se emplea Dreamshaper XL Turbo, cuyo consumo de VRAM no se detalla en la información proporcionada.
- GPU recomendadas: Nvidia (para Dreamshaper XL Turbo); en CPU Intel o Iris Xe se usa OpenVINO con LCM Dreamshaper.
- Cabe en consumer GPU: sí, según la model card, al menos en equipos con GPU Nvidia; también funciona en CPU Intel con OpenVINO.
- Opciones de despliegue: Ollama (para el modelo de escritura), Intel OpenVINO (para el motor de dibujo en CPU/Iris Xe), Dreamshaper XL Turbo (GPU Nvidia), interfaz web local en el navegador.
- Latencia y throughput estimados: no disponibles; la model card remite a `README.txt` para tiempos y opciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (pipelines locales de generación de cómic de extremo a extremo).

## Limitaciones y advertencias

- Proyecto sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de pruebas independientes.
- No se documentan sesgos conocidos ni evaluación de calidad de las imágenes o guiones generados.
- Riesgo de alucinación en el guion generado por el LLM (`qwen2.5:7b`) y de incoherencias visuales entre viñetas, pese al diseño único de personajes.
- Idiomas soportados no disponibles; no se garantiza el correcto funcionamiento en castellano.
- Restricciones de licencia: el proyecto es MIT, pero los modelos subyacentes (`qwen2.5:7b`, Dreamshaper, LCM Dreamshaper, Dreamshaper XL Turbo) tienen sus propias licencias que deben verificarse para uso comercial.
- Dependencia de instalación en Windows mediante scripts `.bat`; no se documenta soporte para Linux o macOS.
- El repositorio ocupa 0,0 GB: los pesos de los modelos se descargan durante la instalación, por lo que se requiere conexión a internet en el primer uso.
- Caveat para producción: no hay datos de latencia, throughput ni estabilidad del pipeline; conviene probarlo en un entorno controlado antes de integrarlo en flujos automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/Yoommm/Inkshot
- Descarga directa del paquete: https://huggingface.co/Yoommm/Inkshot/resolve/main/Inkshot.zip
