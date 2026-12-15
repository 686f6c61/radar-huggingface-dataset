# yamada2wasabi/brain-ai-v2-preview

## Resumen

brain AI v2 (preview) es un paquete de modelos y recursos de inferencia en local para la aplicación de conversación en japonés «brain AI v2», diseñada para funcionar en las agendas electrónicas SHARP Brain (Windows CE) y en Windows de 64 bits, sin conexión a internet. El repositorio lo publica el usuario yamada2wasabi, con autoría de love-linux, y contiene dos modelos compactos de unos 7,2 MB cada uno (uno para conversación general en `v2/` y otro orientado a generación de código en `coderv1/`), un modelo de OCR de 409 KB (`ocr.bin`) y un diccionario enciclopédico en TSV de unos 412 MB (`kb.tsv`) con aproximadamente 1,39 millones de entradas.

El paquete está pensado para un escenario de IA en el borde (edge AI) con presupuesto de memoria y cómputo muy limitado: los modelos se dividen en cuatro ficheros binarios (`model.bin`, `tok.bin`, `decide.bin`, `igc.bin`) que deben colocarse juntos en la misma carpeta para funcionar como un único modelo. No se trata de un modelo autónomo ejecutable con frameworks estándar, sino de artefactos propietarios que solo tienen sentido dentro de la aplicación brain AI v2, que no se distribuye en este repositorio.

Su relevancia radica en mostrar una aproximación práctica a asistentes conversacionales completamente offline sobre hardware de bajo consumo, combinando un modelo generativo minúsculo con recuperación aumentada (RAG) sobre un diccionario local. La información pública disponible es escasa: no se detallan arquitectura, número de parámetros, contexto ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible (tamaño de pesos: ~7,2 MB por modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en formato binario propio) |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | binario propio (`model.bin`, `tok.bin`, `decide.bin`, `igc.bin`); OCR en `ocr.bin`; diccionario en `kb.tsv` |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de los modelos `v2/` y `coderv1/`. Cada uno se distribuye como cuatro ficheros binarios de propósito específico: `model.bin` (pesos del modelo), `tok.bin` (tokenizador), `decide.bin` (posible módulo de decisión o enrutado) e `igc.bin` (función no documentada). El tamaño conjunto de cada modelo es de aproximadamente 7,2 MB, lo que sitúa el número de parámetros en el orden de unos pocos millones en precisión reducida, aunque no se especifica el tipo numérico ni el esquema de compresión.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El diccionario `kb.tsv` se construyó a partir de los títulos y el inicio del cuerpo de artículos de Wikipedia en japonés, y se emplea como base de conocimiento para búsqueda tipo RAG cuando el modelo necesita responder consultas enciclopédicas. El modelo de OCR (`ocr.bin`) se presenta con métricas de desarrollo de 92,5 % de precisión y 11,88 % de tasa de error de carácter, sin detalle sobre su arquitectura.

## Capacidades

- Conversación en japonés mediante el modelo `v2/`, orientado a diálogo cotidiano.
- Generación de código mediante el modelo `coderv1/`, separado del modelo conversacional.
- Búsqueda enciclopédica sobre el diccionario local `kb.tsv` (RAG), con aproximadamente 1,39 millones de entradas; el resto de funciones siguen disponibles aunque no se descargue el diccionario.
- Reconocimiento óptico de caracteres (OCR) sobre imágenes mediante `ocr.bin`.
- Funcionamiento completamente offline: la aplicación no requiere conexión a internet.
- Ejecución en dos entornos: SHARP Brain (Windows CE) y Windows de 64 bits.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes ni modo de razonamiento explícito.

## Casos de uso

- Asistencia conversacional offline en agendas electrónicas SHARP Brain: el modelo `v2/` permite mantener diálogos en japonés sin conexión, lo que resulta adecuado para entornos educativos o sin cobertura donde no se puede depender de servicios en la nube.
- Consulta enciclopédica local: con `kb.tsv` cargado en `brain AI v2/RAG/kb.tsv`, la aplicación puede responder preguntas factuales recuperando entradas de Wikipedia en japonés sin salir del dispositivo.
- Generación de fragmentos de código en Windows de 64 bits: el modelo `coderv1/` está separado del conversacional para tareas de programación, útil en equipos con recursos muy limitados o en escenarios de privacidad donde no se quiere enviar código a un servicio externo.
- Digitalización de texto en dispositivos con cámara o escáner: `ocr.bin` permite extraer texto de imágenes en local, con una precisión de desarrollo del 92,5 %, adecuada para notas o documentos impresos sencillos.
- Demostraciones educativas de IA en el borde: el paquete sirve para ilustrar cómo combinar un modelo generativo pequeño con RAG sobre un diccionario local en hardware de bajo consumo.
- Despliegue en entornos aislados (air-gapped): al no requerir red, el conjunto es aplicable en aulas, laboratorios o dispositivos personales donde la conectividad no está garantizada.
- Integración en la aplicación brain AI v2 para Windows: los ficheros se colocan en rutas concretas (`brain AI v2/モデル/v2/`, `brain AI v2/モデル/coderv1/`, `brain AI v2/モデル/ocr.bin`) y la aplicación los consume directamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado corresponde al OCR en fase de desarrollo: precisión del 92,5 % y tasa de error de carácter del 11,88 %. No hay métricas para los modelos `v2/` ni `coderv1/` (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño de los pesos (unos 7,2 MB por modelo) el requisito de memoria es mínimo, pero no se especifica el consumo real del runtime de la aplicación.
- GPU recomendadas: no disponible; el diseño apunta a ejecución en CPU sobre Windows CE (SHARP Brain) y Windows de 64 bits.
- Cabe en GPU de consumo: no aplica según la documentación; el objetivo declarado es hardware portátil de bajo consumo.
- Opciones de despliegue: únicamente la aplicación brain AI v2 (no incluida en el repositorio). No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros runtimes estándar, dado el formato binario propietario.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio ocupa 0,4 GB, dominado por `kb.tsv` (~412 MB); los modelos suman unos 14,8 MB y el OCR unos 409 KB.
- Nota de compatibilidad: en la cuarta generación de SHARP Brain, salvo los modelos SB5 a SB7, la aplicación puede no arrancar tal cual.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (asistentes conversacionales offline para Windows CE con modelos de pocos megabytes y RAG sobre diccionario local). Los formatos binarios propietarios y la ausencia de especificaciones impiden establecer una comparación cuantitativa con alternativas como modelos pequeños en GGUF para llama.cpp.

## Limitaciones y advertencias

- Las respuestas del modelo y los resultados del OCR pueden contener errores; la propia documentación recomienda verificar la información importante con otras fuentes.
- El contenido del diccionario refleja la fecha de creación y puede estar desactualizado respecto a la información más reciente.
- El OCR no ha completado las pruebas de funcionamiento en hardware real SHARP Brain; las métricas son de desarrollo.
- Los modelos solo funcionan dentro de la aplicación brain AI v2, que no se incluye en el repositorio; los ficheros por sí solos no son ejecutables.
- El formato de pesos es binario propietario y no es compatible con herramientas estándar de inferencia, lo que dificulta la auditoría, la conversión y el despliegue fuera de la aplicación prevista.
- La licencia CC BY-SA 4.0 permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a mantener la atribución; además, la redistribución exige incluir el nombre del autor «love-linux», los enlaces a sus repositorios de GitHub y el fichero `NOTICE.txt`.
- El diccionario `kb.tsv` deriva de Wikipedia en japonés y queda sujeto a la licencia CC BY-SA de los artículos originales.
- No hay información sobre sesgos, riesgos de alucinación más allá del aviso genérico, ni sobre límites de contexto o de idioma distintos del japonés.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y se etiqueta explícitamente como versión de vista previa (プレビュー版), por lo que no debe considerarse una versión estable para producción.

## Enlaces

- Hugging Face: https://huggingface.co/yamada2wasabi/brain-ai-v2-preview
- Descarga directa del diccionario: https://huggingface.co/yamada2wasabi/brain-ai-v2-preview/resolve/main/kb.tsv
- GitHub del proyecto brain AI v2: https://github.com/love-linux/brain-AI-preview
- GitHub BrainAI for Brainux: https://github.com/love-linux/brainai-brainux
- Perfil del autor en GitHub: https://github.com/love-linux
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/deed.ja
- Wikipedia en japonés (fuente del diccionario): https://ja.wikipedia.org/
- Comunidad en Discord (brainAI / Edge AI Lab): https://discord.gg/NyKwGszX
