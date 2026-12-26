# vamskrish/shamverse-schematic

## Resumen

ShamVerse Schematic es un modelo de investigación de código abierto desarrollado por Vamshi Krishna Adam (investigador independiente) cuyo objetivo es la generación de ilustraciones científicas y figuras de investigación editables en formato vectorial SVG. A diferencia de los modelos de difusión texto-a-imagen, este modelo aprende exclusivamente el trazado de coordenadas de nodos en un grafo científico ya fundamentado (etiquetas, etapas y aristas proporcionadas por el usuario), no la interpretación de lenguaje natural ni la comprensión científica del contenido.

El modelo corresponde a la iteración R1 de una línea de investigación nueva y distinta de AetherCanvas. Es un componente pequeño de un sistema mayor que el autor planea ampliar en fases posteriores: un intérprete de texto y ecuaciones fundamentadas, un decodificador vectorial editable, un flujo de ilustración rasterizada y un verificador multimodal independiente. El modelo se inicializa de forma aleatoria (scratch) y se entrena de forma supervisada en un conjunto sintético generado en memoria, sin usar modelos preentrenados, imágenes externas ni datos humanos.

La relevancia ahora mismo es limitada como componente de producción: se trata de un piloto de investigación con 0 descargas y 0 likes en Hugging Face, resultados de entrenamiento pendientes y sin endpoint ni publicación de producción. Su interés reside en la propuesta técnica de descomponer la generación de figuras científicas en piezas verificables (grafo fundamentado, layout aprendido, compositor restringido) frente a la generación de imágenes de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer enmascarado de tres capas, condicionado por adyacencia (graph-conditioned vector layout) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el componente compositor copia etiquetas de la fuente sin renderizado de texto aprendido) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (no se especifica safetensors ni GGUF) |
| Ancho del modelo | 96 |
| Cabezas de atencion | 4 |
| Dimension feed-forward | 192 |
| Entrada | Grafo cientifico tipado y ya fundamentado (etiquetas, etapas, aristas) |
| Salida | Coordenadas de nodos; SVG compuesto por un compositor restringido |
| Framework | PyTorch |
| Version de la linea | R1 |
| Descargas / likes | 0 / 0 |
| Creado / actualizado | 2026-12-26T09:45:41Z / 2026-12-26T09:51:55Z |

## Arquitectura y entrenamiento

La arquitectura es un Transformer enmascarado de tres capas con ancho 96, 4 cabezas de atención y una capa feed-forward de dimensión 192, condicionado por la matriz de adyacencia del grafo de entrada. El modelo aprende las coordenadas de cada nodo; el resto de la figura (etiquetas y aristas) lo compone un script SVG restringido que copia los textos del grafo fuente y aplica comprobaciones estructurales. El autor subraya explícitamente que esas comprobaciones estructurales no deben confundirse con renderizado de texto aprendido ni con comprensión científica.

El entrenamiento se realiza desde inicialización aleatoria con datos sintéticos generados en memoria por un notebook reproducible: 3.072 grafos de ajuste procedentes de cuatro familias, 256 semillas nuevas de esas mismas familias y 256 grafos de dos familias de topología-ancho retenidas. No se usan imágenes externas, figuras de artículos, modelos preentrenados ni datos humanos. El procedimiento es un piloto de layout supervisado con AdamW, tasa de aprendizaje con decaimiento coseno, 384 actualizaciones y tamaño de lote 64. Se incluye a propósito una línea base determinista basada en reglas de referencia, porque las etiquetas definen el orden objetivo; el autor advierte de que superar una línea base sin orden no basta para justificar un servicio neuronal. No hay pretraining a escala fundacional ni alineamiento posterior (RLHF/DPO). El run de Kaggle se envió con GPU T4 x2 (versión 388370066) y los resultados estaban pendientes en el momento del envío.

## Capacidades

- Trazado de coordenadas de nodos sobre un grafo científico tipado y ya fundamentado (etapas, etiquetas y aristas proporcionadas por el usuario).
- Generación de layouts condicionados por la adyacencia del grafo mediante atención enmascarada.
- Composición de SVG estático mediante un compositor restringido que copia etiquetas y aristas del grafo fuente con escapado XML y preservación exacta de etiquetas.
- Cumplimiento de restricciones de seguridad del renderizador: solo etiquetas estáticas, sin URIs remotas ni scripts.
- No soporta generación de texto libre ni interpretación de artículos en lenguaje natural: la entrada debe ser un grafo ya estructurado.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No dispone de capacidades multilingües aprendidas ni modos de pensamiento (etiquetas think), visión, audio o rasterización.
- No hay decodificación especulativa, atención lineal ni innovaciones de inferencia descritas.

## Casos de uso

- Diagramas de flujo experimental en artículos: el modelo recibe un grafo de etapas y transiciones ya extraído (por ejemplo, de unas notas estructuradas) y genera coordenadas de layout para renderizar un SVG editable que el autor puede retocar en Inkscape o Illustrator. Es adecuado porque el layout se aprende sobre topologías de grafo, no sobre texto libre.
- Maquetación automática de figuras de métodos en manuscritos: investigadores que ya tienen los nodos y aristas definidos pueden delegar el posicionamiento inicial para eliminar solapamientos y aristas hacia atrás, y luego ajustar manualmente.
- Generación de figuras para documentación técnica interna: pipelines que ya producen grafos (por ejemplo, desde bases de datos de procesos o grafos de dependencias) pueden obtener un SVG estático con etiquetas preservadas y sin características de seguridad problemáticas (sin scripts ni URIs remotas).
- Pruebas de concepto de layout vectorial en investigación: el código reproducible (notebook, `schematic.py`, `test_schematic.py`) sirve como base para experimentos controlados sobre layout condicionado por grafo frente a líneas base de reglas.
- Evaluación de métricas de layout: útil como banco de pruebas para medir MAE de coordenadas normalizadas, pares solapados, aristas hacia atrás y tasa de aprobación de layout antes de escalar a modelos mayores en fases R2/R3.
- Integración en sistemas con verificación humana: dado que el renderizador solo produce SVG estático con etiquetas escapadas, encaja en flujos donde un revisor humano valida estética y corrección factual antes de publicar la figura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los resultados del run de Kaggle (GPU T4 x2, versión 388370066) estaban pendientes en el momento del envío y que las métricas previstas son MAE de coordenadas normalizadas, pares con solapamiento, aristas hacia atrás, tasa de aprobación de layout, preservación exacta de grafo y etiquetas copiadas, latencia por lote en GPU y memoria pico asignada.

Sí se reportan cuatro pruebas locales superadas: 120 comprobaciones de grafos generados en seis familias, preservación exacta de etiquetas XML escapadas y rechazo de coordenadas inválidas y aristas consigo mismo. El propio autor aclara que son pruebas estructurales en CPU, no métricas de calidad en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con ancho 96, 4 cabezas y feed-forward de 192, el componente es minúsculo y su huella debería ser de pocos megas a decenas de megas, pero no se publican cifras.
- GPU recomendadas: no disponible en la información del modelo. El entrenamiento se ejecutó con NVIDIA T4 x2 en Kaggle (cuota gratuita).
- Compatibilidad con GPU de consumo: muy probable por el tamaño reducido de la red descrita, aunque no se confirma en la documentación.
- Opciones de despliegue: no publicadas. El autor indica explícitamente que no hay release de producción ni endpoint RunPod. La inferencia se plantea desde el notebook de Kaggle o ejecutando `schematic.py` en local con PyTorch.
- Latencia y throughput estimados: no disponibles; se anuncia que la latencia por lote en GPU y la memoria pico asignada se medirán en la evaluación pendiente.
- Almacenamiento: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShamVerse Schematic R1 | Layout de grafo condicionado por adyacencia; compositor SVG restringido | No disponible (ancho 96, 3 capas) | No disponible | No disponible | HF, 0 descargas, sin release de producción |
| StarVector (arXiv:2312.11556) | Generación de SVG desde imagen/texto, de extremo a extremo | No disponible en la información | No disponible | No disponible en la información | Contexto de investigación citado por el autor |
| AnyText (arXiv:2311.03054) | Generación de texto en imágenes con difusión | No disponible en la información | No disponible | No disponible en la información | Contexto de investigación citado por el autor |
| Qwen-Image (arXiv:2508.02324) | Generación de imagen texto-a-imagen | No disponible en la información | No disponible | No disponible en la información | Contexto de investigación citado por el autor |
| PaperBanana (arXiv:2601.23265) | Generación de figuras de artículo | No disponible en la información | No disponible | No disponible en la información | Contexto de investigación citado por el autor |

El autor señala que estos trabajos son contexto de investigación únicamente y que no se copió ningún método, peso ni activo de figuras. La comparación directa de rendimiento no es posible con los datos disponibles.

## Limitaciones y advertencias

- Modelo de investigación en fase R1: 0 descargas y 0 likes; sin endpoint de producción ni release.
- Resultados de entrenamiento pendientes: el run de Kaggle no tenía métricas medidas en el momento del envío.
- Entrada obligatoriamente estructurada: el modelo no interpreta lenguaje natural, artículos ni imágenes; requiere un grafo ya fundamentado con etiquetas y aristas.
- El compositor SVG no implica renderizado de texto aprendido ni comprensión científica; solo reproduce etiquetas y aristas del grafo.
- La línea base determinista de reglas está incluida a propósito; superar una línea base sin orden no justifica el uso neuronal.
- Las pruebas reportadas son estructurales en CPU (120 comprobaciones, escapado XML, rechazo de coordenadas inválidas), no miden calidad visual ni corrección científica.
- Sin alineamiento por RLHF/DPO ni etapa de postentrenamiento.
- Datos exclusivamente sintéticos: no se han validado con figuras científicas reales ni con evaluación experta.
- Licencia no disponible: no puede asumirse uso comercial permitido sin consultar al autor.
- Idiomas no declarados; no hay capacidades multilingües aprendidas.
- Sesgos y riesgo de alucinación: no evaluados en la documentación disponible.
- Requisitos pendientes según el autor: ejemplos científicos reales independientes, evaluación factual y estética por expertos, derechos de las fuentes, verificación de entrada, exactitud visual, robustez de renderizado y revisión de seguridad.
- El renderizador restringe a etiquetas estáticas, sin URIs remotas ni scripts, pero no se ha completado una revisión de seguridad independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vamskrish/shamverse-schematic
- Notebook: ShamVerse_Schematic_R1.ipynb (referenciado en la model card)
- Código fuente: schematic.py (referenciado en la model card)
- Pruebas de seguridad y unitarias: test_schematic.py (referenciado en la model card)
- Manuscrito técnico: SCHEMATIC-R1.tex (referenciado en la model card)
- Figura de arquitectura: architecture.svg (referenciado en la model card)
- Run de Kaggle: https://www.kaggle.com/code/vams2krish/shamverse-schematic-r1 (versión 388370066)
- Qwen-Image: arXiv:2508.02324
- AnyText: arXiv:2311.03054
- StarVector: arXiv:2312.11556
- PaperBanana: arXiv:2601.23265
