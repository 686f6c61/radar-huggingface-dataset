# pa1nz/ragpatch-circuits

## Resumen

ragpatch-circuits es un repositorio de artefactos de investigación publicado por el usuario pa1nz en Hugging Face, no un modelo generativo entrenado. Contiene "circuitos" de atribución por gradiente integrado (IG, integrated gradients) extraídos mediante EAP (edge attribution patching) del motor "folded engine" del proyecto ragpatch. Los artefactos se organizan en celdas agrupadas por longitud de token, con los pasos de IG plegados en el eje de batch.

Las celdas incluidas corresponden a tres tareas de interpretabilidad mecanicista: el circuito IOI (indirect object identification) sobre GPT-2 small, el mismo circuito IOI sobre Qwen2.5 0.5B y una tarea MCQA (multiple-choice question answering) sobre Qwen2.5 0.5B. Cada celda se generó con 100 ejemplos de entrenamiento, batch size de cinco y cinco pasos de gradiente integrado.

El interés del repositorio es metodológico: documenta cómo se extraen y pliegan circuitos de atribución sobre modelos pequeños, con tablas de tiempos y paridad alojadas en el repositorio de GitHub del proyecto. No debe confundirse con un modelo desplegable: no hay pesos de modelo, pipeline ni licencia declarada, y el tamaño del repositorio es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefactos de atribución, no un modelo) |
| Parametros totales | No disponible (los modelos analizados son GPT-2 small y Qwen2.5 0.5B) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene circuitos y artefactos de atribución, no pesos) |

## Arquitectura y entrenamiento

El repositorio no contiene un transformer entrenado, sino resultados de un procedimiento de atribución sobre modelos existentes. El método combina EAP (edge attribution patching) para localizar aristas relevantes en el grafo computacional y gradiente integrado (IG) para refinar la atribución. Los pasos de IG se pliegan en el eje de batch, de modo que varias atribuciones se calculan en paralelo dentro de un mismo lote, agrupadas por longitud de token para reducir el padding.

Las celdas documentadas son tres: IOI sobre GPT-2 small, IOI sobre Qwen2.5 0.5B y MCQA sobre Qwen2.5 0.5B. Cada celda emplea 100 ejemplos de entrenamiento, batch size de cinco y cinco pasos de IG. El autor remite al repositorio de GitHub (Cintu07/ragpatch) para las tablas de tiempos y paridad en docs/results.md; no se detallan en la model card la composición del dataset, el número de tokens procesados ni si hubo ajuste fino.

## Capacidades

- Extracción de circuitos de atribución mediante EAP combinado con gradiente integrado.
- Plegado de pasos de IG en el eje de batch para calcular atribuciones en paralelo.
- Agrupación de lotes por longitud de token para mitigar el coste del padding.
- Aplicación a tareas de interpretabilidad mecanicista: IOI y MCQA.
- Compatibilidad con GPT-2 small y Qwen2.5 0.5B como modelos analizados.
- No incluye generación de texto, tool calling, razonamiento agéntico ni capacidades multimodales.

## Casos de uso

- Análisis de circuitos IOI: permite reproducir y estudiar el circuito de identificación de objeto indirecto en GPT-2 small, un caso canónico de interpretabilidad mecanicista, usando los artefactos de atribución ya calculados.
- Estudio comparado entre modelos: las celdas IOI sobre GPT-2 small y Qwen2.5 0.5B permiten contrastar si el circuito se preserva al cambiar de arquitectura y escala.
- Investigación en MCQA: la celda MCQA sobre Qwen2.5 0.5B sirve para analizar qué componentes del modelo contribuyen a la selección de respuesta en preguntas de opción múltiple.
- Reproducción metodológica: el plegado de pasos de IG en el eje de batch y la agrupación por longitud de token son técnicas reutilizables en pipelines propios de atribución, con el código disponible en GitHub.
- Docencia en interpretabilidad: los artefactos y las tablas de tiempos y paridad facilitan explicar EAP e IG con ejemplos concretos y medibles.
- Validación de implementaciones: las tablas de paridad del repositorio permiten comprobar que una reimplementación de EAP+IG reproduce los resultados del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona tablas de tiempos y paridad en docs/results.md del repositorio de GitHub, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- No aplica VRAM para el propio repositorio: no contiene pesos de modelo.
- Para reproducir las celdas se requiere ejecutar GPT-2 small (124 M de parámetros) y Qwen2.5 0.5B (0.5 B de parámetros); ambos caben en GPU de consumo, como una RTX 3060 o superior, en precisión completa o FP16.
- El cálculo de EAP e IG requiere memoria adicional para gradientes y activaciones; con batch size de cinco y 100 ejemplos por celda, una GPU de 8-12 GB es suficiente en la mayoría de configuraciones.
- Opciones de despliegue: no aplica (no es un modelo servible); el código se ejecuta desde el repositorio de GitHub.
- Latencia y throughput: no disponibles en la información proporcionada; el autor remite a las tablas de tiempos del repositorio.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Modelos analizados | Licencia | Disponibilidad |
|---|---|---|---|---|
| pa1nz/ragpatch-circuits | Circuitos de atribución (EAP + IG) | GPT-2 small, Qwen2.5 0.5B | No disponible | Hugging Face + GitHub |
| Alternativas de circuitos (p. ej. TransformerLens, ACDC) | Librerías y artefactos de interpretabilidad | Varios | No disponible en esta ficha | No disponible |

No se dispone de información suficiente para una comparativa cuantitativa con otros repositorios de circuitos; los datos de parámetros, contexto y rendimiento no aplican a este tipo de artefacto.

## Limitaciones y advertencias

- No es un modelo desplegable: no contiene pesos, tokenizador ni pipeline; no puede usarse para inferencia.
- Cobertura limitada: solo tres celdas (IOI en GPT-2 small, IOI en Qwen2.5 0.5B y MCQA en Qwen2.5 0.5B), con 100 ejemplos y cinco pasos de IG por celda; los resultados pueden no generalizar.
- Licencia no declarada: no se especifican condiciones de uso comercial ni de redistribución; conviene contactar con el autor antes de reutilizar los artefactos.
- Idiomas no declarados: no hay información sobre el idioma de los ejemplos de entrenamiento.
- Riesgo de interpretación errónea: los circuitos de atribución son aproximaciones; EAP e IG pueden producir atribuciones inestables según la configuración.
- Dependencia del repositorio de GitHub para tiempos y paridad: la model card no incluye cifras verificables por sí misma.
- Fecha de creación futura (2026-12-07) y cero descargas: repositorio muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/pa1nz/ragpatch-circuits
- Repositorio de código: https://github.com/Cintu07/ragpatch
- Tablas de resultados: docs/results.md dentro del repositorio de GitHub
