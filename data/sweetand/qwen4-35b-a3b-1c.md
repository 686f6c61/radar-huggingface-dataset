# sweetand/qwen4-35b-a3b-1c

## Resumen

`sweetand/qwen4-35b-a3b-1c` es una adaptación mediante preentrenamiento continuado (CPT) del modelo `Qwen/Qwen4-35B-A3B-FP8` especializada en desarrollo sobre la plataforma 1C:Enterprise. El autor, `sweetand`, la orienta a tareas de asistente de desarrollador 1C: código en lenguaje BSL, estructura de volcados BSL+XML, esquemas XML, navegación por metadatos y prácticas estándar de configuraciones 1C.

El modelo se distribuye tanto como adaptadores LoRA (`qwen4-35b-a3b-1c-adapter.zip` y `qwen4-35b-a3b-1c-dflash2-adapter.zip`) como en formato GGUF cuantizado Q4_K_M junto con ficheros auxiliares para proyección multimodal (`mmproj` y `ple`). La nomenclatura del modelo base indica que se trata de un MoE de 35 000 millones de parámetros totales y aproximadamente 3000 millones activos, aunque la model card no publica especificaciones detalladas más allá de heredar la ventana nativa de Qwen4.

Su relevancia actual radica en que cubre un nicho poco atendido por los modelos generalistas: el desarrollo 1C es muy habitual en el tejido empresarial ruso y de países de la CEI, y este modelo integra el conocimiento de dominio (metadatos, BSL, XML, BSP) sin renunciar a las capacidades heredadas de la base. Con 3870 descargas y 6 likes en la fecha de actualización (26 de diciembre de 2026), la ficha refleja una publicación muy reciente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) heredada de Qwen4-35B-A3B-FP8 |
| Parametros totales | 35 000 millones (según nomenclatura; cifra no verificada en la información disponible) |
| Parametros activos | 3000 millones (según nomenclatura; cifra no verificada) |
| Longitud de contexto | Hereda la ventana nativa de Qwen4; la model card menciona contexto largo 128K+ sin cifra oficial |
| Tipos de cuantizacion | Q4_K_M; adaptadores LoRA en BF16; componente `mmproj` en BF16 |
| Idiomas soportados | Ruso (principal) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M), LoRA adapter (zip), componente multimodelo `mmproj` y `ple` |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 48.3 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `Qwen/Qwen4-35B-A3B-FP8`: un transformer con capas Mixture-of-Experts donde el nombre sugiere 35B parámetros totales y ~3B activos por token. La model card no detalla número de capas, dimensiones ocultas ni número de expertos. Sobre esa base, `sweetand` aplica **preentrenamiento continuado (CPT)** con datos del dominio 1C:Enterprise (BSL, XML, estructura de volcados BSL+XML, esquemas y prácticas de configuración), más un adaptador LoRA adicional documentado como `qwen4-35b-a3b-1c-adapter.zip` y un adaptador variante DFLash2 (`qwen4-35b-a3b-1c-dflash2-adapter.zip`).

No se publica información sobre el volumen de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicó RLHF/DPO. Los detalles de innovaciones técnicas heredadas (modo de razonamiento, tool calling, multimodalidad) se atribuyen explícitamente a Qwen4 en la model card: "Thinking/non-thinking режимы и tool-calling наследуются от базовой Qwen4". El modelo también hereda el soporte de razonamiento variable (parámetro `effort=high` o `thinking Mode=high`).

La model card sugiere un adaptador auxiliar, `Qwen4-35B-A3B-Multilingual-Fix-LoRA` de LPFchan, para mitigar "cuasi-palabras" generadas, recomendando configurar `rank=64` en inferencia porque dicho adaptador fue entrenado con `rank=37`.

## Capacidades

- Generación y refactorización de código BSL (lenguaje de programación de 1C:Enterprise) con adherencia a los estilos internos de 1C y al estándar BSP (Библиотека стандартных подсистем).
- Navegación e interpretación de volcados XML/BSL+XML, incluyendo la estructura de objetos y metadatos de configuraciones 1C; la model card menciona versiones de esquema hasta 2.21.
- Redacción de consultas en el lenguaje de consultas de 1C (caso de ejemplo incluido en la model card: serie de 1024 enteros generada por consulta recursiva).
- Explicación de mecanismos típicos de la plataforma 1C y de configuraciones estándar.
- Ayuda en code review y análisis de código BSL ajeno.
- Soporte de modo de razonamiento (etiquetas think) y modo sin razonamiento, heredado de Qwen4; parámetro `effort=high` o `thinking Mode=high` reconocido.
- Soporte de tool calling y function calling, heredado de Qwen4.
- Capacidad multimodal (pipeline image-text-to-text, ficheros `mmproj` y `ple` suministrados), heredada del base FP8 de Qwen4.
- Multilingüe bilingüe: ruso como idioma principal, inglés como secundario.

## Casos de uso

- **Asistente de desarrollador 1C en IDE**: integrado como backend de un copiloto o extensión, responde peticiones sobre ubicación de módulos, métodos y objetos en un volcado XML del proyecto; el modelo conoce la estructura BSL+XML y sigue las convenciones de nomenclatura de 1C.
- **Generación de consultas 1C complejas**: el caso documentado en la model card (serie de enteros construida íntegramente con el lenguaje de consultas, sin parámetros ni tablas auxiliares) ilustra la práctica de resolver problemas algorítmicos con el lenguaje nativo de la plataforma sin recurrir a post-procesado.
- **Refactorización y revisión de código BSL**: análisis de módulos existentes, propuesta de reescritura conforme al estándar 1C y detección de inconsistencias de estilo; útil en code review de configuraciones legadas.
- **Migración y ajuste de versiones de esquema XML**: edición de objetos XML exportados de 1C, incluyendo versiones 2.21, y validación estructural antes de reimportar en Configurador.
- **Formación técnica e interpretación de BSP**: explicación de submódulos, mecanismos de suscripción, reglas y patrones de la Biblioteca de Subistemas Estándar; útil como copiloto documental para equipos junior.
- **Agente multi-paso con tool calling para inspección de repositorios**: aprovechando la herencia de Qwen4, se pueden construir flujos que alternen lectura de XML, generación de BSL y valideración de resultados; requiere orquestación propia de herramientas.
- **Asistente multimodal para capturas de Configurador**: gracias al componente `mmproj`, el modelo puede recibir capturas de pantalla del entorno de desarrollo y responder preguntas sobre el estado del proyecto, aunque esta modalidad no está documentada con ejemplos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para Q4_K_M**: el repositorio ocupa 48.3 GB e incluye dos adaptadores, dos ficheros GGUF de gran tamaño (`qwen4-35b-a3b-1c-Q4_K_M.gguf` y `qwen4-35b-a3b-1c-dflash2-Q4_K_M.gguf`), `mmproj-qwen4-35b-a3b-1c-BF16.gguf` y `ple-qwen4-35b-a3b-1c.gguf`. Para cargar un único fichero Q4_K_M de 35B se requiere aproximadamente 20-22 GB de VRAM en el peor caso; la model card advierte que el contexto largo 128K+ depende fuertemente del hardware.
- **GPU recomendadas**: para el MoE Q4_K_M caben placas de 24 GB en el límite (RTX 4090, RTX 3090) con contexto reducido; para contexto largo o multimodalidad se recomiendan A100 40/80 GB, H100 o H200.
- **GPU de consumo**: cabe en RTX 4090/3090 con Q4_K_M y contexto moderado; las cuantizaciones adicionales (p. ej. Q3_K_M o Q2_K) no están publicadas en el repo, por lo que no se pueden recomendar variantes más pequeñas.
- **Opciones de despliegue**: la model card menciona explícitamente `vllm`, `strata` y `tensor fold` para los adaptadores LoRA; llama.cpp/Ollama con el fichero GGUF Q4_K_M y los ficheros auxiliares `mmproj` y `ple`; TGI no se menciona pero el formato safetensors/LoRA es compatible con las principales pilas de inferencia.
- **Latencia y throughput**: no disponibles. La naturaleza MoE (3B activos) sugiere latencias de decodificación cercanas a un modelo de 3B siempre que el conjunto de expertos activos esté en VRAM; no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Foco | Disponibilidad |
|---|---|---|---|---|---|
| sweetand/qwen4-35b-a3b-1c | 35B totales / ~3B activos (según nomenclatura) | Heredado Qwen4 (menciona 128K+) | Apache-2.0 | Desarrollo 1C:Enterprise (BSL, XML) | Hugging Face, GGUF + LoRA |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales / ~3B activos | Ventana nativa Qwen4 | Apache-2.0 | Base generalista, multimodal | Hugging Face, FP8 |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador LoRA sobre el base | N/A | Apache-2.0 (heredada) | Mitiga cuasi-palabras en multilingüe | Hugging Face |
| Alternativas generalistas para programación (p. ej. modelos abiertos tipo Llama/Qwen de similar tamaño) | No disponibles en la información | No disponible | No disponible | Programación general, sin foco 1C | No disponible |

No se han encontrado en la información disponible modelos comparables específicamente entrenados para 1C:Enterprise. Las comparaciones deben hacerse contra el base Qwen4-35B-A3B-FP8, que es el referente directo, y contra adaptadores auxiliares de la propia serie.

## Limitaciones y advertencias

- La model card advierte de posibles alucinaciones en nombres de objetos de metadatos, rutas XML y API "típicas"; toda salida debe verificarse en el Configurador o mediante pruebas (la model card sugiere Vanessa como marco de test).
- El comportamiento fuera del dominio 1C puede degradarse respecto al modelo base, ya que el CPT puede producir cierto olvido de capacidades generalistas.
- El rendimiento de herramientas auxiliares (adaptador de corrección multilingüe) requiere configuraciones específicas (`rank=64`) y no está garantizado por el autor del modelo.
- La distribución de códigos de las configuraciones 1C puede incluir bases open source con licencias propias; el usuario debe respetar esas licencias al reutilizar salidas (advertencia explícita en la model card).
- El foco idiomático es ruso/inglés; aunque el modelo base es multilingüe, no se documenta calidad en otros idiomas.
- El contexto 128K+ depende de hardware y no hay datos de rendimiento con contexto largo publicados.
- La información sobre arquitectura (capas, número de expertos) no está detallada; las cifras de parámetros provienen de la nomenclatura y están marcadas como no verificadas.
- El repo es reciente (creado el 24 de diciembre de 2026), con 3870 descargas y 6 likes; la información pública y el ecosistema de pruebas asociadas son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sweetand/qwen4-35b-a3b-1c
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Adaptador de corrección multilingüe recomendado: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Directorio de archivos del modelo (índice de descargas): https://huggingface.co/sweetand/qwen4-35b-a3b-1c/tree/main
