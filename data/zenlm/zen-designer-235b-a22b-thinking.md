# zenlm/zen-designer-235b-a22b-thinking

## Resumen

Zen Designer 235B-A22B Thinking es el checkpoint de razonamiento de diseno de la suite de especialistas independientes Zen LM (`zenlm`), co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. Es un modelo vision-lenguaje multimodal de tipo Mixture of Experts con 235.670.022.896 parametros totales y 22B parametros activos (segun la nomenclatura 235B-A22B del identificador), orientado a razonamiento visual y respuesta a preguntas sobre imagenes y disenos de interfaz.

Su rasgo diferencial es una plantilla de razonamiento dedicada que fuerza una traza de pensamiento paso a paso antes de la respuesta, lo que lo hace adecuado para planificacion visual, critica de maquetacion compleja y analisis de interfaces en lugar de generacion directa. Forma parte de una coleccion con dos checkpoints adicionales: la variante Instruct (sintesis de diseno sin traza explicita) y una version cuantizada en GGUF para ejecucion local.

Es relevante para desarrolladores porque publica bajo licencia Apache-2.0, se distribuye en safetensors compatible con `transformers` y declara soporte de los idiomas ingles y chino, lo que permite integrarlo en pipelines propios sin restricciones de uso comercial. Con fecha de creacion el 25 de septiembre de 2025 y 171 descargas registradas, la documentacion publica es escasa en cuanto a datos de entrenamiento y benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, segun la nomenclatura del modelo; detalles internos no disponibles |
| Parametros totales | 235.670.022.896 |
| Parametros activos | 22B (segun el sufijo A22B del identificador) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; existe una variante GGUF publicada por separado (`zenlm/zen-designer-gguf`) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (biblioteca `transformers`); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 235.670.022.896 parametros totales y aproximadamente 22B parametros activos por token, combinada con capacidades de vision para entrada imagen-texto y salida de texto (pipeline declarado: visual-question-answering). La model card no detalla la configuracion interna de expertos, el mecanismo de atencion ni el codificador visual empleado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO. El unico dato relevante de entrenamiento es la etiqueta `zoo-gym`, que sugiere el uso del entorno o conjunto de datos Zoo Gym del proyecto Zoo Labs Foundation. El checkpoint Thinking incorpora una plantilla de razonamiento dedicada (etiquetas think) que expone trazas de razonamiento paso a paso, diferenciandolo de la variante Instruct. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Razonamiento visual multi-paso mediante traza de pensamiento explicita (plantilla de razonamiento dedicada con etiquetas think).
- Respuesta a preguntas sobre imagenes (visual question answering) para capturas de interfaz, maquetas y composiciones de diseno.
- Critica de maquetacion y planificacion visual: evaluacion de jerarquia, espaciado y estructura de interfaces.
- Generacion de texto descriptivo y analitico sobre contenido visual.
- Capacidad multimodal imagen-texto a texto (pipeline `visual-question-answering`).
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte de tool calling, function calling ni ejecucion autonoma de agentes.

## Casos de uso

- Revision de diseno de interfaces en pipelines de producto: el modelo analiza capturas de pantalla y emite una traza de razonamiento sobre jerarquia visual, contraste y espaciado antes de la recomendacion, lo que facilita auditar sus decisiones.
- Control de calidad visual en CI: se puede invocar el checkpoint sobre capturas generadas en cada build para detectar regresiones de maquetacion y documentar el motivo del rechazo.
- Asistencia a disenadores para planificacion de layouts: dada una referencia visual, el modelo razona paso a paso sobre la estructura de componentes antes de proponer cambios.
- Analisis de documentacion tecnica con diagramas: el modelo puede interpretar capturas y diagramas incluidos en manuales y responder preguntas sobre ellos.
- Evaluacion de accesibilidad visual: al razonar sobre contraste, tamano de tipografia y densidad de informacion, puede servir como primera revision automatizada en revisiones de accesibilidad.
- Extraccion estructurada de informacion de mockups: descripcion de componentes, textos y disposicion en una maqueta para alimentar herramientas de prototipado.
- Soporte multilingue en mercados de ingles y chino: analisis de interfaces localizadas en esos dos idiomas sin depender de modelos cerrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en precision completa (BF16): aproximadamente 471 GB de pesos, por lo que no cabe en ninguna GPU comercial; requiere sharding en multiples aceleradores (por ejemplo, 6-8 H100 de 80 GB).
- VRAM en cuantizacion GGUF (4 bits): estimacion de 120-130 GB, todavia fuera de una GPU consumer; viable en configuraciones multi-GPU o en CPU con memoria del sistema suficiente.
- GPU recomendadas: H100 80GB, A100 80GB o B200 para precision reducida con sharding; RTX 4090 (24 GB) solo para carga parcial con offload a CPU y latencia muy alta.
- No cabe en GPU consumer de forma completa en ninguna cuantizacion habitual.
- Opciones de despliegue: `transformers` (runtime declarado), `llama.cpp` o `Ollama` a traves del repositorio GGUF separado (`zenlm/zen-designer-gguf`). No se documenta soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen Designer 235B-A22B Thinking | 235B totales / 22B activos | no disponible | Apache-2.0 | Hugging Face (171 descargas) |
| Zen Designer 235B-A22B Instruct | 235B totales / 22B activos | no disponible | Apache-2.0 | Hugging Face, mismo proyecto |
| Zen Designer 235B-A22B GGUF | 235B totales / 22B activos | no disponible | Apache-2.0 | Hugging Face, cuantizado |

No se dispone de informacion sobre modelos comparables de terceros en la misma categoria (VLM MoE de razonamiento con ~22B activos) en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento solo cubre ingles y chino, lo que limita su comportamiento en castellano.
- Riesgo de alucinacion en descripciones visuales: no hay datos publicados sobre tasas de error ni evaluaciones; al ser un modelo de razonamiento con traza, debe revisarse la coherencia entre la traza y la respuesta final.
- Idioma: no declara soporte de castellano; su uso en productos en castellano requerira evaluacion empirica previa.
- Contexto maximo no publicado: impide dimensionar el uso con imagenes de alta resolucion o conversaciones largas.
- Ausencia de benchmarks publicos: no es posible comparar su rendimiento con alternativas sin ejecutar evaluaciones propias.
- Tamano muy elevado (471,3 GB en safetensors, 235.670.022.896 parametros): despliegue en produccion exige infraestructura multi-GPU; la variante GGUF es la unica via practica para entornos locales.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse los ficheros `LICENSE` y `NOTICE` del repositorio.
- El checkpoint Thinking consume mas tokens y tiempo que la variante Instruct al emitir trazas de razonamiento; conviene usarlo solo cuando la calidad del analisis compense el coste.
- No se documenta soporte de tool calling ni agentes; no asumir esas capacidades sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen-designer-235b-a22b-thinking
- Checkpoint Instruct: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Version GGUF: https://huggingface.co/zenlm/zen-designer-gguf
- Coleccion Zen Designer: https://huggingface.co/collections/zenlm/zen-designer-interfaces-and-visual-design
- Sitio del proyecto: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
