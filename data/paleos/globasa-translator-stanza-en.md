# Paleos/globasa-translator-stanza-en

## Resumen

`Paleos/globasa-translator-stanza-en` es una exportación a ONNX de los modelos pequeños de inglés de Stanza (versión 1.15.1), el toolkit de NLP de Stanford. No se trata de un modelo entrenado desde cero ni afinado: son los pesos preentrenados de Stanza convertidos a formato ONNX para poder ejecutarse en el navegador mediante `onnxruntime-web`, dentro del traductor Globasa que el autor mantiene en el par Apertium inglés → globasa (eng→glb).

El modelo cumple dos funciones dentro de ese pipeline: el etiquetado morfosintáctico (PoS, con etiquetas UPOS, Penn y rasgos morfológicos) que sirve para podar las lecturas ambiguas que genera Apertium, y el análisis de dependencias que alimentan los pasos de correferencia y de cláusulas relativas basados en reglas. Es, por tanto, una pieza de infraestructura lingüística más que un modelo generativo: no produce texto, sino anotaciones estructuradas.

Su relevancia es acotada pero concreta: demuestra cómo llevar un pipeline NLP clásico (Stanza + Apertium) a un entorno puramente cliente sin servidor, con cuantización int8 solo de pesos en las matrices grandes del parser y con verificación automática de que las predicciones ONNX coinciden con las de Stanza original sobre el conjunto de test UD English EWT. El repositorio ocupa 0,1 GB y las descargas registradas son 0 en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BiLSTM (tagger y parser de Stanza) exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa por frases, sin ventana fija documentada) |
| Tipos de cuantización | int8 weight-only (DequantizeLinear) en las matrices grandes del parser; vectores de palabras int8 por fila con escala float32 |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`.onnx`), más `.vocab.json`, `.dict.json`, `.txt`, `.i8`, `.scale` |

## Arquitectura y entrenamiento

El modelo base es `stanfordnlp/stanza-en`, que internamente usa una arquitectura BiLSTM para el etiquetador PoS y para el parser de dependencias. La exportación incluye dos etiquetadores PoS (`combined_nocharlm` y `gum_nocharlm`, este último como segunda opinión sobre etiquetas Penn) y un parser de dependencias (`combined_nocharlm`) que emite puntuaciones de arco y relaciones; la decodificación del árbol se hace en JavaScript (MST). También se incluye el diccionario de lemas de Stanza, podado a las entradas que cambian la entrada del parser, y los vectores de palabras compartidos de CoNLL 2017 (las 100.000 palabras más frecuentes, int8 por fila con escala float32 por fila).

No hay entrenamiento ni ajuste en este repositorio: son pesos preentrenados de Stanza convertidos. Los datos de entrenamiento originales son treebanks de Universal Dependencies, principalmente English EWT (CC BY-SA 4.0) y GUM (CC BY 4.0). La innovación técnica está en la conversión y verificación: los scripts de exportación comprueban en cada ejecución que los etiquetadores ONNX predicen lo mismo que Stanza sobre UD English EWT test (como máximo un 0,05 % de palabras pueden diferir por empates de coma flotante; difieren 4 de 25.094), y que el parser reproduce las cabezas y relaciones de Stanza dadas las mismas etiquetas. La cuantización int8 solo de pesos del parser no produjo árboles distintos en el conjunto de test.

## Capacidades

- Etiquetado PoS en inglés con etiquetas UPOS, Penn Treebank y rasgos morfológicos (feats).
- Análisis de dependencias (dependency parsing) con puntuaciones de arco y relaciones; el árbol se decodifica en JS.
- Lematización mediante el diccionario de lemas de Stanza podado.
- Representaciones de palabras estáticas (word vectors CoNLL 2017, top 100.000, int8 + escala).
- Ejecución en navegador vía `onnxruntime-web`, sin servidor.
- Integración con Apertium para podar lecturas ambiguas y alimentar pasos de correferencia y cláusulas relativas.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Traducción inglés → globasa en el navegador: el modelo etiqueta y parsea la frase en el cliente y el pipeline Apertium usa esas anotaciones para desambiguar; encaja porque el coste computacional es bajo y no requiere backend.
- Podado de lecturas Apertium: las etiquetas PoS descartan análisis morfológicos incompatibles antes de la transferencia, reduciendo ambigüedad en la salida.
- Resolución de correferencia basada en reglas: el parse de dependencias identifica sujetos y antecedentes para los pasos de correferencia del traductor.
- Tratamiento de cláusulas relativas: la estructura de dependencias permite aislar la cláusula relativa y reordenarla según las reglas del par eng→glb.
- Herramienta educativa o de demostración de NLP clásico en el navegador: sirve para mostrar PoS y árboles de dependencias sin instalar Stanza ni Python.
- Preprocesado ligero en aplicaciones web de análisis lingüístico en inglés: al ser ONNX y pequeño (0,1 GB), se puede cargar bajo demanda en un cliente.
- Verificación de pipelines de conversión: los scripts de exportación y sus comprobaciones sirven de referencia para quien quiera portar otros modelos de Stanza a ONNX.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las precisiones Penn de Stanza sobre EWT test y las comprobaciones de equivalencia de la exportación:

| Métrica | Valor |
|---|---|
| Precisión Penn en EWT test, tagger `combined` | 96,0 |
| Precisión Penn en EWT test, tagger `gum` | 93,0 |
| Palabras con predicción distinta ONNX vs. Stanza (EWT test) | 4 de 25.094 (≤ 0,05 %) |
| Árboles distintos tras cuantización int8 del parser (test) | 0 |

No se han publicado resultados de UAS/LAS numéricos ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el repositorio completo son 0,1 GB y los ficheros ONNX individuales son aún menores, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU y en el navegador con WebGPU/WebAssembly vía `onnxruntime-web`.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.), aunque no es necesario.
- Opciones de despliegue: `onnxruntime-web` (navegador), ONNX Runtime (CPU/GPU), integración en pipelines JS; no está pensado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser modelos pequeños de Stanza y ejecutarse por frases, la latencia esperada es de milisegundos por frase en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Paleos/globasa-translator-stanza-en` | BiLSTM ONNX (PoS + parser) | en | por frase | CC BY-SA 4.0 | Hugging Face |
| `stanfordnlp/stanza-en` | BiLSTM (PyTorch) | en | por frase | CC BY-SA 4.0 (pesos) | Hugging Face / Stanza |
| spaCy `en_core_web_sm` | CNN/transformer pequeño | en | por documento | MIT | spaCy |
| UDPipe English | BiLSTM/transformer | en | por frase | varía por treebank | LINDAT |

La comparación se limita a la categoría de herramientas de anotación lingüística; no hay datos de rendimiento comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Solo inglés: no procesa otros idiomas ni texto multilingüe.
- No es un modelo generativo: no produce texto, no razona, no hace tool calling ni agentes.
- Depende de la calidad de los treebanks de entrenamiento (EWT, GUM); puede fallar en dominios muy alejados (jerga, texto técnico, redes sociales).
- Riesgo de errores en frases largas o mal puntuadas, ya que procesa por frases y el parser decodifica el árbol en JS.
- La licencia CC BY-SA 4.0 es copyleft: obliga a compartir bajo la misma licencia las obras derivadas y exige atribución; conviene revisar su compatibilidad con el uso comercial previsto.
- La cuantización int8 del parser no cambió árboles en test, pero no hay garantía fuera de ese conjunto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto personal, sin soporte ni mantenimiento garantizado.
- No hay cifras publicadas de latencia, throughput ni UAS/LAS numéricos.

## Enlaces

- Hugging Face: https://huggingface.co/Paleos/globasa-translator-stanza-en
- Modelo base: https://huggingface.co/stanfordnlp/stanza-en
- Stanza: https://stanfordnlp.github.io/stanza/
- ONNX Runtime Web: https://onnxruntime.ai/
- Repositorio de scripts de exportación: https://github.com/Palaeos/GlobasaLexiTools
- Paper de Stanza: Qi, Zhang, Zhang, Bolton y Manning (2020), *Stanza: A Python Natural Language Processing Toolkit for Many Human Languages*.
