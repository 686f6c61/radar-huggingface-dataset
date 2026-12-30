# saddam213/MiniMax-H3-Video-NPU2

## Resumen

MiniMax-H3-Video-NPU2 es una conversión del modelo de generación de vídeo MiniMax-H3 (en su variante ClipProj 4B) para ejecutarse sobre las NPU AMD XDNA2 integradas en los procesadores Ryzen AI 300 y posteriores. Lo publica el usuario saddam213 y no es un modelo nuevo ni reentrenado: los pesos originales se reempaquetan en los formatos de bloque que leen los kernels de la NPU, junto con el codificador de texto y el decodificador que corren a su lado. El repositorio ocupa 42,3 GB y consta de 11 ficheros (39,3 GB de pesos, `model.config` y tokenizador).

Su relevancia es acotada pero específica: permite ejecutar localmente un modelo de texto a vídeo de la familia MiniMax-H3 sin GPU dedicada, usando el paquete .NET `TensorStack.FastFlowLM` como único runtime compatible. La licencia heredada del modelo original (MiniMax H3 Community License Agreement) impone restricciones geográficas severas, y la propia model card añade una prohibición explícita de descarga y uso desde California y el Reino Unido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (conversión de MiniMax-H3 ClipProj 4B; el modelo base es de generación de vídeo texto a vídeo, arquitectura exacta no detallada) |
| Parametros totales | 4B (según la denominación ClipProj 4B de la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos reempaquetados en formatos de bloque para kernels NPU XDNA2) |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License Agreement (`license: other`) |
| Formato de pesos | Formatos propietarios de bloque para NPU XDNA2, gestionados por `TensorStack.FastFlowLM` (.NET); no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

No hay información en la documentación disponible sobre la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, número de capas o composición del dataset). Lo que sí se detalla es la naturaleza de esta publicación: una conversión de pesos, no un entrenamiento. Los pesos de MiniMax-H3, de la variante Turbo de lightx2v y del proyector ClipProj de NicoLab28 se reempaquetan en los formatos de bloque que consumen los kernels de la NPU AMD XDNA2, e incluyen el codificador de texto y el decodificador necesarios para la inferencia.

La innovación técnica relevante no está en el modelo sino en el destino de ejecución: aprovechar la NPU integrada de los Ryzen AI 300 (XDNA2) para inferencia de difusión de vídeo mediante `TensorStack.FastFlowLM`, un runtime .NET que lee directamente los ficheros del repositorio. El repositorio es autocontenido: se descarga a una carpeta y se indica como `FastFlowLMOptions.ModelPath`. No funciona en otros runtimes.

## Capacidades

- Generación de vídeo a partir de texto (text to video), según la model card.
- Incluye codificador de texto y decodificador empaquetados junto a los pesos principales.
- Integración con la variante Turbo del modelo base, orientada a reducir pasos de muestreo.
- Uso del proyector ClipProj de NicoLab28 como componente del pipeline.
- Ejecución en NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) mediante `TensorStack.FastFlowLM`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo.

## Casos de uso

- Generación de clips de vídeo en local en portátiles con Ryzen AI 300: el modelo se ejecuta sobre la NPU integrada sin necesidad de GPU dedicada, lo que permite prototipar texto a vídeo en equipos de consumo.
- Creación de material de previsualización para producción audiovisual: clips cortos generados a partir de descripciones textuales para validar guiones o storyboards antes de rodar.
- Automatización de contenido para redes sociales: generación por lotes de vídeos breves a partir de prompts, aprovechando la variante Turbo para reducir el coste por muestra.
- Investigación en eficiencia de inferencia: el repositorio sirve como referencia para estudiar el reempaquetado de pesos de modelos de difusión de vídeo a formatos de bloque para NPU XDNA2.
- Desarrollo de aplicaciones .NET de escritorio con generación de vídeo embebida: `TensorStack.FastFlowLM` permite integrar el pipeline en aplicaciones .NET sin dependencias de Python ni CUDA.
- Evaluación comparativa de backends NPU frente a GPU: útil para medir latencia y consumo en Ryzen AI frente a soluciones con GPU dedicada en el mismo modelo base.
- Demostraciones offline en entornos sin conexión o con requisitos de privacidad: al ser un repositorio autocontenido de 42,3 GB, todo el pipeline corre localmente sin llamadas a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad de vídeo (FVD, CLIP score), latencia ni throughput.

## Requisitos de hardware

- NPU obligatoria: AMD XDNA2 integrada en Ryzen AI 300 series y posteriores. No se indica soporte para otras NPU ni para GPU.
- VRAM/RAM: no disponible. El repositorio pesa 42,3 GB (39,3 GB de pesos en 11 ficheros), por lo que se necesita espacio en disco equivalente y memoria del sistema suficiente para cargar los pesos; la cifra exacta no se documenta.
- GPU dedicada: no aplica; el modelo no corre en otros runtimes según la model card.
- Runtime: exclusivamente `TensorStack.FastFlowLM` (.NET), configurando `FastFlowLMOptions.ModelPath` a la carpeta de descarga.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles; el modelo no es compatible con esos runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Video-NPU2 (esta ficha) | 4B (ClipProj) | No disponible | NPU AMD XDNA2 (Ryzen AI 300+) | MiniMax H3 Community License | Hugging Face, repo de 42,3 GB |
| MiniMaxAI/MiniMax-H3 | No disponible | No disponible | No disponible en la información | MiniMax H3 Community License | Hugging Face (modelo base) |
| lightx2v/Minimax-h3-Turbo | No disponible | No disponible | No disponible en la información | No disponible | Hugging Face (variante Turbo del base) |
| NicoLab28/ClipProj-MiniMax-H3 | 4B (según denominación) | No disponible | No disponible en la información | No disponible | Hugging Face (proyector ClipProj) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Restricción geográfica de la licencia: MiniMax H3 Community License Agreement no concede derechos en Estados Unidos, la Unión Europea, el Reino Unido ni Corea del Sur sin aprobación de MiniMax. Afecta directamente a usuarios en España.
- Prohibición adicional de la model card: no descargar, acceder ni usar desde California ni el Reino Unido, por normativa de gobernanza de IA (California Assembly Bill 853 y Senate Bill 1000).
- Dependencia total de un runtime propietario: solo funciona con `TensorStack.FastFlowLM` (.NET) sobre NPU AMD XDNA2; no hay soporte para GPU, CPU ni otros frameworks.
- Es una conversión de pesos, no un modelo nuevo: la calidad de generación depende íntegramente de los modelos originales y no hay garantías de que el reempaquetado preserve el comportamiento exacto.
- Repositorio muy grande (42,3 GB) y sin cuantizaciones alternativas documentadas, lo que limita el despliegue en equipos con poco almacenamiento.
- Sin información sobre sesgos, idiomas soportados, riesgo de alucinación visual ni límites de contexto; no hay benchmarks publicados.
- Riesgo de obsolescencia del formato: los formatos de bloque específicos de la NPU pueden quedar ligados a versiones concretas de `TensorStack.FastFlowLM`.
- Autor individual (saddam213) con 0 descargas y 0 likes en el momento de la consulta; sin proceso de revisión comunitario visible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/saddam213/MiniMax-H3-Video-NPU2
- Modelo base MiniMaxAI/MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Variante Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- Proyector ClipProj: https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3
