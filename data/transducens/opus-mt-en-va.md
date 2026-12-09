# Transducens/opus-mt-en-va

## Resumen

Opus-mt-en-va es un modelo de traduccion automatica ingles-valenciano desarrollado por el grupo Transducens de la Universitat d'Alacant. Se trata de un fine-tuning completo del modelo OPUS-MT en-ca de Helsinki-NLP, una arquitectura Marian transformer de aproximadamente 72,5 millones de parametros, reentrenado para producir la variedad valenciana estandar de la Academia Valenciana de la Lengua (AVL) en lugar del catalan central que genera el modelo base.

El modelo resuelve un problema muy concreto: la mayoria de sistemas de traduccion al catalan producen formas del catalan central (`aquest`, `seva`, `tenir`) cuando el destino es valenciano (`este`, `seua`, `tindre`). Para ello se entrena sobre 14,68 millones de pares de frases procedentes del corpus paralelo AINA CA-EN, cuyo lado catalan se convierte automaticamente a valenciano mediante la herramienta AVLizador 2.0.1.

Es relevante por su rendimiento: sobre FLORES+ devtest mejora el modelo base en +8,6 puntos de chrF++ y alcanza un 100% de formas valencianas correctas (GD = 1,000), manteniendo un tamano reducido que permite inferencia rapida en CPU. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT) |
| Parametros totales | 72.484.311 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado frase a frase; maximo de generacion de 256 tokens nuevos) |
| Tipos de cuantizacion | int8 (exportacion CTranslate2 incluida en `ct2/`); pesos fp32 en safetensors |
| Idiomas soportados | ingles (en) como origen, valenciano (ca, variedad valenciana) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX y CTranslate2 (int8) |

## Arquitectura y entrenamiento

El modelo es un MarianMT estandar, un transformer encoder-decoder con atencion completa, heredado de Helsinki-NLP/opus-mt-en-ca. El fine-tuning afecta a todos los pesos excepto los embeddings de tokens y posicionales: se entrenan 44 de los 73 millones de parametros. El entrenamiento usa pesos fp32 con productos matriciales en TF32, lotes de 512 pares de frases, 10 epocas (286.740 pasos) y una tasa de aprendizaje de 3e-4 con 1.000 pasos de calentamiento, constante y con decaimiento lineal en las dos ultimas epocas. Se conserva el checkpoint con mejor chrF++ sobre 1.000 frases de validacion (paso 284.000).

Los datos de entrenamiento son 14.680.687 pares ingles-valenciano extraidos del corpus AINA CA-EN (excluyendo validacion y test). Aproximadamente 6,7 millones de pares no contienen ninguna forma que difiera entre valenciano y catalan. El lado valenciano es automatico: el catalan del corpus se convierte con AVLizador 2.0.1, que combina reglas y un modelo de lenguaje KenLM (avlizador-kenlm-va) para resolver homografos. Se eliminaron los pares en los que el lado catalan perdia informacion numerica del ingles. La decodificacion configurada por defecto es busqueda por haces con 5 haces y hasta 256 tokens nuevos.

## Capacidades

- Traduccion de texto de ingles a valenciano, frase a frase.
- Generacion de formas valencianas estandar AVL (`este`, `seua`, `tindre`, `servix`, `que vinga`, `anglés`).
- Inferencia rapida en CPU mediante la exportacion CTranslate2 int8 incluida.
- Integracion directa con la libreria `transformers` (`AutoModelForSeq2SeqLM`, `AutoTokenizer`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidad multilingue limitada exclusivamente al par en-va.

## Casos de uso

- Traduccion de documentacion administrativa: el modelo genera la terminologia y las formas verbales valencianas exigidas por la AVL, adecuado para organismos publicos de la Comunitat Valenciana que deben publicar en valenciano normativo.
- Localizacion de webs y aplicaciones: al ser un modelo de 72 M de parametros con exportacion int8, puede desplegarse en servidores modestos o incluso en el propio navegador/servidor de aplicacion para traducir cadenas de interfaz en lotes.
- Subtitulado y traduccion de contenido audiovisual: procesando el texto por frases (como se entreno) y con busqueda por haces de 5, produce salidas estables para flujos de post-edicion.
- Traduccion de articulos academicos y abstracts: el modelo mantiene buen rendimiento fuera de dominio (69,55 chrF++ en ACAData), util para revistas y repositorios que publican resumenes en valenciano.
- Preprocesamiento en pipelines de datos: traduccion masiva de corpus ingleses a valenciano para aumentar datasets de entrenamiento o evaluacion en PLN de bajo recursos.
- Atencion al cliente en valenciano: traduccion de respuestas generadas en ingles por un LLM a valenciano normativo antes de mostrarlas al usuario, con verificacion posterior de cifras.
- Traduccion de documentacion tecnica y manuales: combinable con un corrector o un segundo paso de revision para textos largos divididos en frases.

## Benchmarks y rendimiento

Resultados publicados en la model card. GD es la proporcion de formas valencianas entre las que difieren del catalan (1 = siempre valenciana).

FLORES+ devtest (1.012 frases, dominio general, no vistas en entrenamiento):

| Sistema | chrF++ | BLEU | COMET-22 | COMET-Kiwi | GD |
|---|---|---|---|---|---|
| OPUS-MT en-ca (base) | 54,73 | 29,04 | 0,7650 | 0,7323 | 0,120 |
| base + AVLizador | 54,48 | 28,88 | 0,7617 | 0,7286 | 0,992 |
| este modelo | 63,06 | 40,24 | 0,8554 | 0,8357 | 1,000 |

AINA devtest (14.783 frases) y ACAData test (10.000 frases, fuera de dominio):

| Sistema | AINA chrF++ | AINA COMET-22 | AINA GD | ACAData chrF++ | ACAData COMET-22 | ACAData GD |
|---|---|---|---|---|---|---|
| OPUS-MT en-ca (base) | 57,29 | 0,7434 | 0,132 | 58,02 | 0,7911 | 0,096 |
| base + AVLizador | 58,86 | 0,7437 | 0,989 | 60,01 | 0,7910 | 0,996 |
| este modelo | 77,47 | 0,8600 | 0,995 | 69,55 | 0,8768 | 0,999 |

Contra las mismas frases convertidas con AVLizador 2.0.1, el modelo obtiene 64,22 chrF++ (frente a 55,42 de base + AVLizador). La referencia humana de FLORES+ tiene un GD de solo 0,576, ya que sigue criterios de las universidades valencianas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (72 M de parametros); unos 0,3 GB en int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona bien en T4, RTX 3060 y superiores, aunque no necesita GPU.
- Cabe en cualquier GPU de consumo e incluso en CPU: la exportacion CTranslate2 int8 esta pensada para inferencia rapida en CPU.
- Opciones de despliegue: `transformers` (PyTorch), CTranslate2 (carpeta `ct2/`), ONNX Runtime, y servidores compatibles con endpoints de Hugging Face. No se documenta soporte especifico para vLLM, llama.cpp ni Ollama (son para modelos generativos, no para Marian).
- Latencia y throughput: no se publican cifras concretas; por tamano y cuantizacion int8, el rendimiento en CPU es de decenas de frases por segundo en hardware moderno (estimacion, no dato del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ FLORES+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transducens/opus-mt-en-va | 72,5 M | frase a frase | 63,06 | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-ca (base) | ~73 M | frase a frase | 54,73 | Apache 2.0 | Hugging Face |
| base + AVLizador (pipeline) | ~73 M + KenLM | frase a frase | 54,48 | Apache 2.0 / abierta | Hugging Face + GitHub |
| Modelos NLLB-200 (variante catalana) | 600 M - 54 B | hasta 512 tokens | no disponible para valenciano | CC-BY-NC (no comercial) | Hugging Face |

La ventaja principal frente al modelo base y frente al pipeline base + AVLizador es la mejora simultanea en calidad general (chrF++, COMET) y en la proporcion de formas valencianas, sin necesidad de un paso posterior de conversion.

## Limitaciones y advertencias

- El valenciano de entrenamiento es automatico: el modelo aprende tambien las convenciones y errores de AVLizador 2.0.1.
- Puede perder cifras: en FLORES+, 6 de las 196 frases con numeros omiten alguno en la salida (el modelo base, 30). Es imprescindible revisar los numeros en produccion.
- Traduce una frase a la vez; los textos largos deben dividirse en frases antes de la inferencia.
- Solo cubre el par ingles-valenciano; no traduce desde valenciano ni a otras lenguas.
- Riesgo de alucinacion y de traducciones literales en dominios muy alejados del corpus AINA; el rendimiento cae fuera de dominio (aunque sigue siendo superior al base).
- La referencia humana de FLORES+ sigue criterios distintos (universidades valencianas), por lo que parte de la divergencia con la referencia no es un error del modelo.
- Cualquier test construido a partir del corpus AINA CA-EN probablemente solapa con el entrenamiento; no debe usarse para evaluacion limpia.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento (AINA CA-EN) son CC-BY 4.0 de Projecte AINA y requieren atribucion.
- Sesgos: no se documentan analisis especificos de sesgo de genero o demografico; al ser un modelo de traduccion, puede reproducir sesgos presentes en el corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Transducens/opus-mt-en-va
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-ca
- Dataset de entrenamiento: https://huggingface.co/datasets/projecte-aina/CA-EN_Parallel_Corpus
- Herramienta AVLizador: https://github.com/transducens/AVLizador
- Modelo KenLM de valenciano: https://huggingface.co/Transducens/avlizador-kenlm-va
- Dataset ACAData: https://huggingface.co/datasets/BSC-LT/ACAData
