# Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2 es una cuantización mixta de 2,98 bits por peso (bpw) publicada por Tyne-kor sobre el modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, una variante "abliterated" de la familia Muse Glimmer 1.5 de 30B parámetros. El paquete está pensado para ejecutarse en Apple Silicon mediante MLX y el runtime propio del autor (Muse R6.2), que incluye un lanzador local con interfaz de chat, soporte multimodal de imagen, vídeo y texto, y un mecanismo de recuperación ante bucles repetitivos.

El modelo resuelve el problema de ejecutar en local un modelo multimodal de 30B en Macs con memoria unificada de 64 GB, algo inviable con pesos en fp16 (~60 GB). La cuantización oQh v2 usa trellis sobre bloques de 16 × 16 en 104 matrices grandes y precisión mixta de 2, 3 y 4 bits en 416 matrices lineales, alcanzando 14,73 GB de pesos. La calibración y el ensamblaje completo requirieron 11 h 10 min 50 s en un Mac mini.

La relevancia es doble: por un lado, es un ejemplo práctico de cuantización trellis de precisión mixta (frente a la conversión afín de 2 bits estándar de MLX); por otro, la variante "uncensored/abliterated" evita los filtros de rechazo de la familia base, lo cual tiene implicaciones legales y de seguridad importantes en producción. El modelo está publicado bajo licencia Apache 2.0 y soporta inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No detallada en la información disponible; familia Muse Glimmer 1.5 multimodal (vision-language-image-text-to-text) |
| Parametros totales | 30B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQh v2 trellis con precisión mixta: 2, 3 y 4 bits en 416 matrices lineales; media ponderada 2,98 bpw; bloques de 16 × 16 en las 104 matrices mayores |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 15,0 GB; pesos declarados 14,73 GB), librería mlx |

## Arquitectura y entrenamiento

No se han publicado detalles del entrenamiento del modelo base Muse Glimmer 1.5 (número de tokens, composición del dataset, RLHF/DPO, innovaciones técnicas). El modelo base es propiedad de la familia "meta-models" y la variante Uncensored de OpenUncensored deriva de un proceso de "abliteration" que elimina los mecanismos de rechazo, según los tags del repositorio.

La cuantización oQh v2 (oQh trellis) es la innovación principal del repositorio: a diferencia de la conversión afín estándar de 2 bits de MLX, reparte las matrices lineales en precisión mixta según su rol (2, 3 y 4 bits) y aplica una búsqueda de códigos trellis por bloques de 16 × 16 en las 104 matrices más grandes. La media ponderada final sobre las 416 matrices lineales da 2,98 bits por peso. La calibración y el ensamblaje tardaron 11 h 10 min 50 s en un Mac mini. El runtime R6.2 incluye además un mapa de vocabulario especializado para acelerar el coreano y una gestión explícita de repeticiones: si el modelo repite el mismo tramo en razonamiento, la inferencia termina y se intenta responder; si la repetición llega al cuerpo de la respuesta, se detiene la petición con un error explícito.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Capacidad multimodal vision-language-image-text-to-text: análisis de imágenes y vídeo.
- Razonamiento multimodal y respuesta a entradas conjuntas de imagen y texto.
- Razonamiento de múltiples pasos mediante modo de razonamiento (con etiquetas think) antes de responder.
- Tool calling / function calling simple, según los ejemplos del autor (llamadas a herramientas básicas).
- Integración con agentes locales (Orca, Pi; inspiración en DeepSeek Harness para extensiones de lectura de archivos).
- Variante "abliterated": elimina los mecanismos de rechazo del modelo base.
- Modo de escritura y reescritura de borradores en coreano.

## Casos de uso

- **Asistente local de escritura y redacción en coreano o inglés**: el modelo genera borradores y explicaciones de conceptos complejos. En el Mac mini M4 Pro del autor, la primera palabra tarda ~15,8 s y la respuesta completa ~18,2 s, suficiente para tareas de borrador, revisión de texto o explicación de conceptos.
- **Agente local con acceso a archivos**: el autor demostró un uso con Pi/Orca en el que el modelo lee archivos locales (por ejemplo, presupuestos de impresión) y verifica precios y plazos. El runtime limita duplicaciones y detecta lecturas repetidas sin progreso.
- **Asistente multimodal de escritorio**: soporta entrada de imagen y vídeo para consultas de descripción, extracción o respuesta visual.
- **Tool calling en automatizaciones locales**: llamadas a herramientas sencillas y encadenamiento limitado en un entorno de escritorio, apropiado para tareas de bajo perfil de riesgo.
- **Análisis de documentos y extracción de información**: uso con la extensión de lectura de archivos en agentes como Pi, con manejo de cambios puntuales en los datos.
- **Investigación sobre cuantización extrema**: el repositorio es referencia práctica para evaluar la viabilidad de cuantización trellis de 2,98 bpw en Apple Silicon con MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento publicados son latencias del autor en un Mac mini M4 Pro con 64 GB de memoria unificada (pesos 14,73 GB, runtime R6): mediana de 15,80 s hasta el primer texto visible y 18,22 s hasta completar la respuesta, sobre cuatro prompts de escritura en coreano.

## Requisitos de hardware

- Memoria unificada mínima recomendada: 64 GB (probado en Mac mini M4 Pro). Los pesos ocupan ~14,73 GB (repo 15,0 GB) y hay que dejar margen para el sistema, el runtime y contexto.
- Compatibilidad: Apple Silicon M3 o superior, macOS 26.4 o superior; el instalador requiere ~20 GB de espacio libre y descarga 16,51 GB en primera instalación (133 MB de runtime + archivos de modelo).
- Cabe en equipos consumer Apple Silicon con 64 GB; no se ha probado en configuraciones de 32 GB.
- Despliegue: runtime propio Muse R6.2 (ZIP macOS arm64, con `Start.command`), librería MLX. Otros runtimes necesitan soporte de trellis T2 de Muse combinado con pesos afines de 3/4 bits.
- Latencia y throughput: mediana 15,80 s hasta el primer token y 18,22 s hasta completar la respuesta en Mac mini M4 Pro; no se han publicado métricas de generación continua.

## Comparativa con modelos similares

No se ha podido identificar alternativas de la misma categoría con los datos disponibles. La única referencia directa en el repositorio es el modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (sin cuantizar) y la familia Muse Glimmer 1.5 de meta-models; no se ofrecen datos de comparación numérica con otros modelos.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2) | 30B (sin verificar) | No disponible | Apache 2.0 | MLX/safetensors, 14,73 GB | Solo macOS Apple Silicon con el runtime de Tyne-kor |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B (sin verificar) | No disponible | Apache 2.0 | No disponible | Hugging Face |
| Muse-Glimmer-1.5-30B (original meta-models) | 30B (sin verificar) | No disponible | Apache 2.0 (vía license_link) | No disponible | No disponible |

## Limitaciones y advertencias

- Variante "uncensored/abliterated": los filtros de rechazo están eliminados. No es apropiada en producción para usuarios finales sin filtros adicionales y tiene implicaciones legales y éticas.
- Sesgos: no se documentan, pero la abliteración suele dejar expuestos sesgos y contenido sensible del modelo base.
- Riesgo de alucinación: es un modelo de 30B y no se han publicado benchmarks de fiabilidad; los datos numéricos y de precios deben verificarse, como el propio autor señala con el ejemplo del precio de impresión.
- Idiomas limitados: solo inglés y coreano; no hay soporte declarado de castellano.
- Contexto no documentado: no se conoce la longitud de ventana, lo que impide planificar cargas de contexto largo.
- Dependencia de un runtime propietario externo al ecosistema (Muse R6.2). El ZIP no está notarizado por Apple; macOS puede pedir aprobación manual.
- Otros runtimes (Ollama, llama.cpp, vLLM) no funcionan directamente: hace falta soporte de trellis T2 Muse junto con pesos afines de 3/4 bits.
- El lanzador solo escucha en local, lo que limita el despliegue en red.
- Calidad de cuantización 2,98 bpw: las matrices de 2 bits reducen la fidelidad; no hay evidencia publicada de evaluaciones de calidad frente al modelo base.
- Tamaño de parámetros sin verificar según el recuento de Hugging Face.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2)
- [Modelo base (OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored)](https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored)
- [Licencia del modelo original](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE)
- [Descarga del runtime ZIP (macOS arm64)](https://huggingface.co/Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2/resolve/9a331c3eec713e3231c75c8a14f447bcc77e84ad/runtime/Muse-R6.2-macOS-arm64.zip?download=true)
- [Checksum SHA-256 del ZIP](./runtime/Muse-R6.2-macOS-arm64.zip.sha256)
- [Notas de versión R6.2](./runtime/R6.2.md)
- [Guía de instalación para agentes](./INSTALL.md)
- [Instalación manual](./runtime/README.md)
- [Ejemplos reales](./EXAMPLES.md)
- [Notas del cargador](./LOADING.md)
- [Patch del splash R6.2](./runtime/splash-r6.2.patch)
- [DeepSeek Harness (referencia del autor)](https://github.com/deepseek-ai/deepseek-harness/tree/c66d0951286d8351e85186dc50d660ae2703ba4c)
