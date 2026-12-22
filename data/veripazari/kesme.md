# veripazari/kesme

## Resumen

`veripazari/kesme` no es un modelo de lenguaje generativo, sino un repositorio de Hugging Face que empaqueta el tokenizador BPE `kesme-tr-32k`, desarrollado originalmente por ozgurcanyildiz y redistribuido por VeriPazarı con documentación en turco. Su propósito es resolver un problema concreto: los pre-tokenizadores basados en expresiones regulares de estilo GPT (como el patrón `'(?i:[sdmt]|ll|ve|re)`) rompen los sufijos del turco escritos tras apóstrofo (`Ankara'da`, `Türkiye'mizde`), fragmentándolos en piezas sin valor morfológico. Kesme sustituye esa regla por `'\p{L}+`, de modo que el apóstrofo y las letras siguientes forman un único fragmento.

El resultado es un tokenizador de vocabulario 32.727 entrenado sobre texto web turco con presencia de inglés y código, disponible en formato Hugging Face (`tokenizer.json`) y tiktoken (`kesme.tiktoken`), con identificadores idénticos entre ambos. Según la documentación, requiere entre un 26 % y un 45 % menos de tokens que `o200k_base`, Qwen3 y `cl100k_base` sobre turco, con un vocabulario de 3 a 6 veces menor, lo que se traduce en más contenido turco por ventana de contexto y menos pasos de avance por respuesta.

El repositorio incluye además una herramienta de evaluación comparativa (`kesme eval`) que mide eficiencia y dos controles lingüísticos: supervivencia de sufijos y precisión de corte morfológico. Es relevante ahora para cualquiera que entrene o ajuste modelos en turco, porque el coste en tokens del turco con tokenizadores anglocéntricos es un cuello de botella directo en contexto útil y latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE a nivel de byte con pre-tokenizador regex personalizado |
| Parámetros totales | No aplica (no es un modelo de lenguaje); vocabulario de 32.727 tokens |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible (no aplica a un tokenizador) |
| Tipos de cuantización | No disponible (no aplica) |
| Idiomas soportados | Turco (`tr`), con entrenamiento sobre texto turco que incluye inglés y código |
| Licencia | MIT |
| Formato de pesos | `tokenizer.json` (Hugging Face) y `kesme.tiktoken` (tiktoken) |

## Arquitectura y entrenamiento

Kesme es un BPE a nivel de byte. La innovación principal está en el pre-tokenizador: los tokenizadores BPE de la familia GPT-2, GPT-4, Llama 3 o nanochat dividen el texto con una regex antes de fusionar bytes dentro de cada fragmento, y esa regex empieza con la regla de contracciones inglesas `'(?i:[sdmt]|ll|ve|re)`. En turco, los sufijos de caso tras nombre propio se escriben con apóstrofo, de modo que la regla captura la primera letra del sufijo y deja el resto suelto: `Türkiye'mizde` se parte como `Türkiye | 'm | izde`. Kesme reemplaza esa regla por `'\p{L}+`, agrupando apóstrofo y letras en un único fragmento, con lo que `'da`, `'dan` y `'nın` pasan a ser tokens compartidos entre nombres propios, mientras las contracciones inglesas siguen dividiéndose igual (`don | 't`).

El vocabulario `kesme-tr-32k` se entrenó sobre texto web turco que incluye inglés y código, con 32.768 tokens objetivo (32.727 reales). El repositorio incluye dos entrenadores: uno en Rust basado en Hugging Face `tokenizers` y otro de referencia en Python puro, además de un conversor que reconstruye las listas de fusión de Hugging Face a partir de los rankings de tiktoken. Las pruebas verifican igualdad id a id entre ambos formatos sobre el vocabulario real de 50.000 tokens de GPT-2, Unicode aleatorio y el propio tokenizador; una comprobación puntual sobre 4.000 documentos turcos e ingleses no encontró diferencias. No se documentan datos de RLHF ni de ajuste por preferencias, al no tratarse de un modelo generativo.

## Capacidades

- Tokenización y detokenización BPE a nivel de byte para turco, con preservación de sufijos tras apóstrofo.
- Compatibilidad dual: carga como `PreTrainedTokenizerFast` desde `tokenizer.json` y como codificador tiktoken mediante `kesme.bpe.load_dir`.
- Identificadores idénticos entre los formatos Hugging Face y tiktoken.
- Pre-tokenizador alternativo (`--pattern tr`) reutilizable para entrenar tokenizadores propios sobre otros corpus.
- Entrenamiento de tokenizadores desde cero con `kesme train`, con backend Rust (Hugging Face tokenizers) o Python de referencia.
- Herramienta de evaluación comparativa (`kesme eval`) sobre ficheros Parquet, con métricas de tokens por palabra, bytes por token, porcentaje de palabras con 3 o más tokens, integridad de sufijos `'ek` y precisión y exhaustividad de corte morfológico.
- Inspección de divisiones con `kesme split` frente a patrones de referencia (`cl100k`, `o200k`, etc.).
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni modo de pensamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: usar `kesme-tr-32k` como tokenizador base reduce entre un 26 % y un 45 % los tokens necesarios frente a `o200k_base`, Qwen3 y `cl100k_base`, lo que permite incluir más texto turco en la misma ventana de contexto durante el preentrenamiento.
- Ajuste fino de modelos existentes con vocabulario ampliado: el repositorio permite entrenar un tokenizador nuevo con `kesme train --pattern tr` sobre un corpus propio y compararlo con el tokenizador original mediante `kesme eval` antes de decidir un cambio de vocabulario.
- Evaluación de tokenizadores de terceros en turco: `kesme eval -c turkish.parquet -t hf:Qwen/Qwen3-0.6B -t tiktoken:cl100k_base` produce métricas de eficiencia y de integridad morfológica que permiten comparar candidatos con datos reproducibles.
- Reducción de latencia en inferencia en producción: al necesitar menos tokens por palabra, cada petición en turco requiere menos pasos de avance, lo que disminuye el coste por respuesta en servicios desplegados con modelos que usen este tokenizador.
- Procesamiento de texto turco para búsqueda y recuperación: la preservación de sufijos tras apóstrofo (`'da`, `'dan`, `'nın`) mejora la consistencia de los tokens compartidos entre nombres propios, útil en indexación y coincidencia de entidades.
- Análisis lingüístico y morfológico automatizado: las métricas de precisión de corte morfológico y de supervivencia de sufijos permiten auditar hasta qué punto un tokenizador respeta los límites de morfema en turco.
- Integración en pipelines de tokenización con tiktoken: el formato `kesme.tiktoken` se carga con `load_dir` y produce los mismos identificadores que la versión de Hugging Face, lo que facilita sustituir tokenizadores en infraestructura ya basada en tiktoken.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a la evaluación sobre el conjunto de test de FineWeb-2 `tur_Latn`, con el tokenizador entrenado únicamente sobre la partición de entrenamiento.

| Tokenizador | Vocab | Tokens/palabra ↓ | Bytes/token ↑ | 3+ tokens ↓ | `'ek` intacto ↑ | Precisión de corte morfológico ↑ | Exhaustividad morfológica |
|---|---:|---:|---:|---:|---:|---:|---:|
| ytu-ce-cosmos/turkish-gpt2 | 50.257 | 1,553 | 5,41 | 4,8 % | 85,0 % | 0,804 | 0,143 |
| **kesme-tr-32k** | 32.727 | **1,651** | 5,09 | 7,3 % | **96,7 %** | **0,824** | 0,236 |
| TURKCELL/Turkcell-LLM-7b-v1 | 48.351 | 1,935 | 4,34 | 15,8 % | 98,2 % | 0,504 | 0,224 |
| gemma-3 | 262.144 | 2,202 | 3,82 | 23,5 % | 96,3 % | 0,449 | 0,344 |
| Llama-3.2 | 128.000 | 2,225 | 3,78 | 27,5 % | 79,0 % | 0,370 | 0,340 |
| o200k_base (GPT-4o) | 200.019 | 2,233 | 3,76 | 27,5 % | 75,8 % | 0,413 | 0,359 |
| Mistral-Nemo | 131.072 | 2,504 | 3,35 | 35,8 % | 80,5 % | 0,365 | 0,429 |
| Qwen3 | 151.643 | 2,590 | 3,24 | 39,2 % | 58,1 % | 0,369 | 0,402 |
| cl100k_base (GPT-4) | 100.277 | 2,986 | 2,81 | 51,5 % | 57,9 % | 0,297 | 0,452 |
| DeepSeek-V3 | 128.000 | 3,140 | 2,68 | 54,9 % | 77,0 % | 0,286 | 0,479 |
| gpt2 | 50.257 | 3,780 | 2,22 | 64,9 % | 59,2 % | 0,272 | 0,575 |

Según la documentación, kesme-tr-32k necesita un 26 % menos de tokens que `o200k_base`, un 36 % menos que Qwen3 y un 45 % menos que `cl100k_base` sobre turco retenido. La exhaustividad morfológica (0,236) es inferior a la de tokenizadores con vocabularios mucho mayores, y la propia model card advierte de que el efecto de la corrección de la regex es menor de lo que cabría esperar.

## Requisitos de hardware

- No requiere GPU: es un tokenizador, se ejecuta en CPU.
- Consumo de memoria despreciable; el repositorio en Hugging Face ocupa 0,0 GB según los metadatos.
- No aplican requisitos de VRAM ni modelos de GPU recomendados.
- Despliegue mediante la librería `tokenizers` de Hugging Face (`PreTrainedTokenizerFast`), la librería `tiktoken` con `kesme.bpe.load_dir`, o la propia CLI `kesme` instalada con `pip install -e .`.
- Latencia y throughput: no disponibles en la información proporcionada. La documentación no publica cifras de velocidad de tokenización.

## Comparativa con modelos similares

| Tokenizador | Vocab | Tokens/palabra en turco ↓ | `'ek` intacto ↑ | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| kesme-tr-32k | 32.727 | 1,651 | 96,7 % | MIT | Hugging Face y tiktoken |
| ytu-ce-cosmos/turkish-gpt2 | 50.257 | 1,553 | 85,0 % | No disponible en la información | Hugging Face |
| TURKCELL/Turkcell-LLM-7b-v1 | 48.351 | 1,935 | 98,2 % | No disponible en la información | Hugging Face |
| o200k_base (GPT-4o) | 200.019 | 2,233 | 75,8 % | No disponible en la información | tiktoken |
| cl100k_base (GPT-4) | 100.277 | 2,986 | 57,9 % | No disponible en la información | tiktoken |

Frente a `ytu-ce-cosmos/turkish-gpt2`, kesme-tr-32k obtiene peor ratio de tokens por palabra (1,651 frente a 1,553) pero mejor integridad de sufijos (96,7 % frente a 85,0 %) y mejor precisión de corte morfológico (0,824 frente a 0,804), con un vocabulario un 35 % menor. Frente a Turkcell-LLM-7b-v1, kesme gana en tokens por palabra y en precisión morfológica, pero pierde en integridad de sufijos (96,7 % frente a 98,2 %). Frente a los tokenizadores de GPT-4 y GPT-4o, la ventaja en tokens por palabra y en integridad de sufijos es amplia y se consigue con un vocabulario entre 3 y 6 veces menor.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite tool calling ni agentes. Cualquier expectativa de uso como LLM es incorrecta.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes, y el tamaño declarado es 0,0 GB; conviene verificar que los ficheros del tokenizador estén realmente presentes antes de depender de él.
- La model card está redactada en turco y es una traducción y archivo de VeriPazarı del trabajo original de ozgurcanyildiz; la fuente canónica es el repositorio de GitHub del autor.
- El único idioma declarado es `tr`. El rendimiento en otros idiomas no está documentado, más allá de que el entrenamiento incluyó inglés y código.
- La exhaustividad morfológica es baja (0,236) en comparación con tokenizadores de vocabulario grande como DeepSeek-V3 (0,479) o gpt2 (0,575): el tokenizador conserva sufijos, pero no necesariamente corta en límites de morfema.
- La propia documentación advierte de que el efecto de la corrección de la regex es menor de lo esperado, por lo que las ganancias atribuibles solo al pre-tokenizador deben interpretarse con cautela.
- El benchmark se realizó sobre FineWeb-2 `tur_Latn`; el comportamiento en dominios distintos (jurídico, técnico, código) no está documentado.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía. Conviene conservar el aviso de copyright original de ozgurcanyildiz.
- Los datos de la model card no incluyen información sobre sesgos, alucinación ni latencia, al no ser aplicables a un tokenizador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/kesme
- Repositorio original en GitHub: https://github.com/ozgurcanyildiz/kesme
- Plataforma que archiva la ficha: https://veripazari.com.tr
- Integración continua del proyecto: https://github.com/ozgurcanyildiz/kesme/actions/workflows/ci.yml
- Gráfica de tokens por palabra: https://raw.githubusercontent.com/ozgurcanyildiz/kesme/main/docs/tokens-per-word.svg
