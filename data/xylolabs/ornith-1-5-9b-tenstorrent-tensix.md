# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix es una distribución cuantizada del modelo Ornith-1.5-9B, publicada por Xylolabs y optimizada para su ejecución sobre aceleradores Tenstorrent Tensix. El modelo base lo desarrolla Ornith Team (ornith-ai), y esta variante concreta aplica cuantización post-entrenamiento en formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) sobre los pesos en bf16, empleando la herramienta tensix-bfp-gptq v0.1.0.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: traslada un LLM de 9B parámetros al ecosistema de NPUs de Tenstorrent, un hardware alternativo a las GPU de NVIDIA, con el objetivo de reducir el coste y la dependencia energética de la inferencia. El paquete `bfp4/` ocupa 8,231 GB empaquetado frente a los 17,91 GB del bf16 original, con una divergencia media de KL de 0,0545 respecto a la referencia bf16.

Según la model card, el modelo base Ornith-1.5 está construido sobre Qwen3.5 (arquitectura con capas DeltaNet), lo que condiciona tanto su tokenizador como su plantilla de chat y su soporte de modo de razonamiento. La información disponible sobre el modelo base es limitada: la model card de esta distribución no detalla el número de tokens de entrenamiento ni los benchmarks del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas DeltaNet y atención (base Qwen3.5) |
| Parámetros totales | 9B (según nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat4_b (entradas DeltaNet, Q/K/V de atención y MLP), bfloat8_b (salidas DeltaNet y atención), resto en bf16 |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | MIT (con licencia Apache 2.0 upstream de Qwen en `UPSTREAM_QWEN_LICENSE`) |
| Formato de pesos | safetensors (carpeta `bfp4/`), con scripts `pack_tensix.py` y `verify_grid.py` para empaquetado en Tensix |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B se apoya en Qwen3.5, según declara la licencia upstream incluida en el repositorio. La model card de esta distribución menciona explícitamente capas DeltaNet junto a capas de atención, lo que sugiere una arquitectura híbrida de atención lineal y atención completa, aunque no se detalla la proporción ni la disposición de cada tipo de capa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica de esta distribución es el pipeline de cuantización para Tensix: `tensix-bfp-gptq` aplica GPTQ con formatos de bloque bfloat4 y bfloat8 sobre los pesos del modelo base, y los scripts incluidos permiten empaquetar los pesos en el formato que consumen las NPUs Tensix y verificar el round-trip de los valores empaquetados. La model card reporta una divergencia media de KL de 0,0545 frente al bf16 original, frente a 0,0375 de una cuantización Q4_K_M con imatrix para llama.cpp, lo que sitúa la pérdida de calidad de esta variante ligeramente por encima de la de una cuantización de 4 bits convencional.

## Capacidades

- Generación de texto conversacional en inglés y coreano, con plantilla de chat propia del modelo base.
- Modo de razonamiento activable o desactivable mediante el parámetro `enable_thinking` de la plantilla de chat (etiquetas think).
- Carga mediante `AutoModelForImageTextToText`, lo que sugiere soporte de entrada multimodal en el modelo base, aunque la model card no detalla qué modalidades ni con qué resolución.
- Ejecución sobre NPUs Tenstorrent Tensix mediante el pipeline de empaquetado incluido.
- Compatibilidad con `transformers` y `device_map="auto"` para inferencia en GPU convencional usando los pesos bfp4.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal de esta distribución es servir inferencia de un LLM de 9B sobre NPUs Tensix, aprovechando el empaquetado `bfp4/` y los scripts de verificación para validar la integridad de los pesos antes de poner el servicio en producción.
- Evaluación de alternativas de hardware: permite comparar latencia, throughput y calidad (KL de 0,0545 frente a bf16) de un mismo modelo sobre Tensix frente a GPU, útil para equipos que valoran diversificar su infraestructura de inferencia.
- Prototipado en `transformers`: con la carpeta `bfp4/` cargada en bf16 y `device_map="auto"`, se puede usar el modelo en una estación de trabajo con GPU para validar prompts y plantillas de chat antes de trasladar el despliegue a la NPU.
- Asistentes conversacionales en inglés y coreano: el modelo cubre ambos idiomas, por lo que encaja en productos de atención al cliente o asistentes internos dirigidos a esos mercados, siempre que se valide la calidad real del base.
- Generación de texto con control de razonamiento: el flag `enable_thinking` permite alternar entre respuestas directas de baja latencia y respuestas con cadena de razonamiento, útil para enrutar consultas simples y complejas en un mismo servicio.
- Investigación en cuantización de bajo nivel: los formatos bfloat4_b y bfloat8_b y la comparación con Q4_K_M hacen de este repositorio un banco de pruebas para estudiar el impacto de la cuantización en bloque sobre la calidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización:

| Variante | Tamaño empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| `bfp4/` (Tensix) | 8,231 | 0,0545 |
| Q4_K_M-imat (llama.cpp) | 5,780 | 0,0375 |
| bf16 (original) | 17,91 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: los pesos `bfp4/` ocupan 8,231 GB empaquetados; cargados en `transformers` con `dtype=torch.bfloat16` según el ejemplo de la model card, el consumo en memoria será sustancialmente mayor, previsiblemente en el rango de 18-20 GB más caché KV.
- GPU recomendadas para la ruta `transformers`: A100, H100 o RTX 4090 (24 GB) para la carga en bf16; en GPUs de 16 GB no cabe sin cuantización adicional.
- Cabe en GPU de consumo: sí, en RTX 4090 y modelos con 24 GB o más si se respeta la carga en bf16; en tarjetas de 16 GB requeriría una cuantización distinta a la empaquetada.
- Despliegue en NPU: Tenstorrent Tensix, mediante `pack_tensix.py` y `verify_grid.py` incluidos en `bfp4/`.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText`, y el pipeline de empaquetado Tensix; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta carpeta concreta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix (esta ficha) | 9B | no disponible | MIT | Hugging Face, 157 descargas | Cuantizado para Tensix, KL 0,0545 |
| ornith-ai/Ornith-1.5-9B (base) | 9B | no disponible | MIT | Hugging Face | Pesos bf16 originales, 17,91 GB |
| Q4_K_M-imat de Ornith-1.5-9B (llama.cpp) | 9B | no disponible | MIT | Referenciado en la model card | 5,780 GB, KL 0,0375, ecosistema llama.cpp |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de otros autores.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés y coreano; el rendimiento en castellano no está verificado y probablemente sea inferior.
- La cuantización introduce degradación medible: la KL media de 0,0545 es superior a la de una cuantización Q4_K_M con imatrix (0,0375), por lo que en tareas sensibles a la precisión conviene validar contra el bf16 original.
- La información sobre el modelo base es escasa: no hay datos publicados de benchmarks, contexto máximo ni composición del entrenamiento, lo que dificulta evaluar su calidad antes de desplegarlo.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM generativo, requiere validación en producción.
- Sesgos: no documentados en la model card; al desconocerse la composición del dataset de entrenamiento no se pueden evaluar sesgos de dominio.
- Restricciones de licencia: el modelo se distribuye bajo MIT, pero incorpora componentes de Qwen3.5 bajo Apache 2.0 con su aviso de copyright en `UPSTREAM_QWEN_LICENSE`; los scripts `pack_tensix.py` y `verify_grid.py` son Apache 2.0. Es necesario conservar ambos avisos en la redistribución.
- Dependencia de hardware específico: el objetivo del repositorio es la NPU Tensix; fuera de ese hardware, la carpeta `bfp4/` solo es utilizable como pesos cargables en `transformers`, no como formato nativo de GPU.
- El repositorio tiene 157 descargas y 0 likes, lo que indica una adopción muy baja y escasa validación por parte de la comunidad.

## Enlaces

- [Hugging Face: Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix)
- [Modelo base: ornith-ai/Ornith-1.5-9B](https://huggingface.co/ornith-ai/Ornith-1.5-9B)
- [Repositorio de código tensix-bfp-gptq v0.1.0](https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0)
- [Herramientas del repositorio (pack_tensix.py, verify_grid.py)](https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools)
- [Documentación de Tenstorrent](https://docs.tenstorrent.com)
- [Página de la release Ornith-1.5](https://ornith.ai/ornith_1_5.html)
