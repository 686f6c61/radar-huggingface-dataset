# ypsilon-lab/shqip-tokenizer-48k

## Resumen

`ypsilon-lab/shqip-tokenizer-48k` es un tokenizador Byte-Level BPE de vocabulario 49.152 disenado especificamente para albanes (variedad tosca estandar, `sq`) con cobertura equilibrada de ingles educativo y matematicas. Lo desarrolla el laboratorio independiente ypsilon-lab y no es un modelo de lenguaje, sino el componente de tokenizacion que se situa antes de un LLM: convierte texto en IDs y viceversa. Su relevancia actual radica en que la mayoria de tokenizadores multilingues genericos (Llama-3, GPT-4, Qwen) fragmentan el albanes en exceso, encareciendo el entrenamiento y la inferencia en ese idioma.

El tokenizador se entrena desde cero en Python sobre kernels Metal propios ejecutados con MLX en un Apple M4 Pro, con un corpus efectivo de 3,0 GB que combina FineWeb-2 `als_Latn` (70%), Wikipedia albanesa (10%), FineWeb-Edu (15%) y OpenWebMath (5%). El resultado son 48.880 merges BPE aprendidos sobre 256 bytes base y 16 tokens especiales, con vocabulario alineado a 128/256/1024 para matmuls de embedding eficientes en GPU.

La familia Shqip incluye cuatro variantes (16k, 32k, 48k y 64k) que comparten corpus, normalizador y pre-tokenizador; esta de 48k es la recomendada por el autor para LLMs bilingues de 1B a 7B parametros. Incluye plantilla ChatML y tokens de chat, lo que permite usarlo directamente en pipelines de instruccion sin trabajo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE (256 bytes base + 48.880 merges aprendidos + 16 tokens especiales) |
| Parametros totales | no aplicable (tokenizador, no modelo neuronal) |
| Parametros activos | no aplicable |
| Longitud de contexto | no aplicable (el contexto lo fija el LLM que lo use) |
| Tipos de cuantizacion | no aplicable |
| Idiomas soportados | Albanes (`sq`, tosco estandar) e ingles (`en`); cobertura secundaria de matematicas y LaTeX |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json`, `tokenizer_config.json` (libreria Hugging Face `tokenizers`) |

## Arquitectura y entrenamiento

El tokenizador sigue un esquema Byte-Level BPE puro con biyeccion completa respecto a la secuencia de bytes UTF-8, lo que garantiza cero tokens `<unk>` y round-trip exacto. Antes del BPE se aplica normalizacion Unicode NFC (critica para el albanes, donde `ë`/`Ë` y `ç`/`Ç` deben quedar en forma canonica) y un pre-tokenizador regex de estilo Llama-3/GPT-4 que respeta `\p{L}`, grupos de hasta tres digitos `\p{N}{1,3}`, cliticos albaneses como `t'i` o `s'ka` y contracciones inglesas. El vocabulario incluye 8.373 tokens (17,13%) que codifican directamente morfemas e inflexiones albanesas con `ë`/`ç`.

El entrenamiento se ejecuto integramente en GPU sobre Apple Silicon con cuatro kernels Metal personalizados (`mx.fast.metal_kernel`). Los primeros 512 merges se aplicaron estrictamente en secuencia 1-a-1; a partir de ahi se uso batching disjunto sin conflictos (ratio >= 0,96, `max_batch` <= 64). El proceso completo tardo 8,94 s en 1.508 superpasos GPU, con un throughput efectivo de 5.469,1 merges/s y una tabla hash de pares de 16.777.216 slots (128 MB). El corpus se construyo a partir de 4.724.899 chunks unicos, de los que se cargaron los 1.499.875 mas frecuentes (13.306.887 tokens de byte iniciales, `min_word_freq >= 2`).

## Capacidades

- Tokenizacion y detokenizacion lossless de texto albanes e ingles con round-trip exacto del 100% en los 400 documentos held-out.
- Compresion optimizada para albanes: 4,54 bytes/token en web albanesa y 4,28 bytes/token en Wikipedia albanesa.
- Cobertura equilibrada de ingles educativo (4,37 bytes/token) y matematicas/LaTeX.
- Manejo nativo de ortografia albanesa con normalizacion NFC de diacriticos.
- Plantilla de chat ChatML incluida en `tokenizer_config.json`.
- Tokens especiales: `<|begin_of_text|>`, `<|end_of_text|>`, `<|pad|>`, `<|im_start|>`, `<|im_end|>`, `<|thought|>`, `<|/thought|>` (etiquetas think para modos de razonamiento).
- Paridad exacta de IDs entre el runtime nativo MLX y la libreria `tokenizers` de Hugging Face.
- No soporta tool calling, agentes, vision ni audio por si mismo: esas capacidades dependen del LLM que lo utilice.

## Casos de uso

- Entrenamiento de LLMs bilingues albanes-ingles de 1B a 7B parametros: el autor lo recomienda explicitamente para esta escala; al reducir la fertilidad a 1,39-1,58 tokens/palabra en albanes, se ahorra entre un 15% y un 30% de tokens frente a tokenizadores genericos, lo que se traduce en menos FLOPs por documento y mayor longitud efectiva de contexto.
- Fine-tuning de modelos base existentes para albanes: sustituir el tokenizador original por este y reentrenar la capa de embedding permite adaptar un LLM multilingue a albanes con un corpus mas pequeno, gracias a la mejor compresion.
- Aplicaciones de atencion al cliente en albanes: un LLM con este tokenizador procesa conversaciones multi-turno con menos tokens por turno, lo que abarata la inferencia y permite ventanas de contexto mas largas con el mismo presupuesto de memoria.
- Procesamiento de corpus y analitica de texto albanes: la biyeccion byte a byte y el round-trip exacto permiten indexar, buscar y reconstruir documentos sin perdida, util en pipelines de busqueda o archivo digital.
- Modelos educativos y de matematicas en ingles: la mezcla 15% FineWeb-Edu y 5% OpenWebMath mantiene una fertilidad de 1,41 en texto educativo y 1,77 en matematicas, adecuada para tutoria o resolucion de problemas.
- Despliegue en Apple Silicon: al estar entrenado y validado con MLX, encaja en flujos de trabajo locales en Mac con M-series, por ejemplo prototipado rapido de tokenizacion antes de entrenar en la nube.
- Investigacion sobre tokenizacion multilingue: la familia de cuatro tamanos con el mismo corpus permite estudiar el compromiso entre tamano de vocabulario y compresion por idioma de forma controlada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 400 documentos held-out:

| Fuente held-out | Docs | Bytes/token | Chars/token | Fertilidad (tok/palabra) | Round-trip exacto |
|---|---:|---:|---:|---:|---:|
| FineWeb-2 (`als_Latn`, web albanesa) | 100 | 4,54 | 4,24 | 1,39 | 100,0% |
| Wikipedia (`20231101.sq`, albanes) | 100 | 4,28 | 4,04 | 1,58 | 100,0% |
| FineWeb-Edu (`sample-10BT`, ingles) | 100 | 4,37 | 4,35 | 1,41 | 100,0% |
| OpenWebMath (matematicas/LaTeX) | 100 | no disponible | no disponible | no disponible | no disponible |

Comparativa interna de la familia Shqip (datos del autor):

| Variante | Vocabulario | Fertilidad albanes | Bytes/token albanes | Fertilidad ingles | Fertilidad matematicas | Escala recomendada |
|---|---:|---:|---:|---:|---:|---|
| shqip-tokenizer-16k | 16.384 | 1,70 | 3,85 | 1,65 | 2,04 | Edge, <=150M |
| shqip-tokenizer-32k | 32.768 | 1,55 | 4,21 | 1,48 | 1,85 | 150M-1B |
| shqip-tokenizer-48k | 49.152 | 1,49 | 4,40 | 1,41 | 1,77 | 1B-7B |
| shqip-tokenizer-64k | 65.536 | 1,44 | 4,53 | 1,37 | 1,73 | 7B+ |

## Requisitos de hardware

- El tokenizador en si es un componente de CPU: no requiere VRAM ni GPU para inferencia en produccion; el coste de memoria es de unos pocos MB (vocabulario de 49.152 entradas y tabla de merges).
- El entrenamiento se realizo en un Apple M4 Pro con 48 GB de memoria unificada y GPU Metal, con un pico de tabla hash de 128 MB.
- Para tokenizar en produccion basta con la libreria `tokenizers` de Hugging Face en cualquier CPU moderna; tambien existe runtime nativo MLX para Apple Silicon.
- El LLM que lo utilice marcara los requisitos reales: para un modelo de 1B-7B con este vocabulario, las necesidades tipicas son de 8-16 GB de VRAM en cuantizacion de 4-8 bits en GPUs consumer (RTX 4090, RTX 3090) y de 24-80 GB en precision completa en A100/H100.
- Despliegue del tokenizador: integrado en vLLM, TGI, llama.cpp u Ollama a traves del `tokenizer.json`; no requiere servidor propio.
- Latencia y throughput del tokenizador: no disponibles de forma aislada; el autor solo reporta throughput de entrenamiento (5.469,1 merges/s).

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Fertilidad albanes | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| shqip-tokenizer-48k | 49.152 | sq, en | 1,49 (familia) | Apache 2.0 | Hugging Face |
| Llama-3 tokenizer | 128.256 | multilingue | no disponible | Llama 3 Community License | Hugging Face |
| GPT-4 (cl100k/o200k) | 100.256 / 200.000 | multilingue | no disponible | propietaria | solo API |
| Qwen2.5 tokenizer | 151.643 | multilingue | no disponible | Apache 2.0 (segun variante) | Hugging Face |

No se dispone de mediciones publicas de fertilidad en albanes para los tokenizadores genericos comparados en la informacion proporcionada; la comparacion cuantitativa directa queda por tanto como "no disponible". La ventaja declarada del shqip-tokenizer-48k es su especializacion: un vocabulario cuatro veces menor que Llama-3 pero con mejor compresion en albanes segun los datos del autor.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, razona ni responde preguntas por si mismo; debe combinarse con un LLM.
- Sesgo de dominio: el corpus esta dominado por web albanesa (70%) y Wikipedia (10%); el rendimiento en registros formales, tecnicos o dialectos distintos del tosco estandar puede degradarse.
- Cobertura limitada fuera de albanes e ingles: la fertilidad en otras lenguas no esta documentada y probablemente sea pobre.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index); deben tomarse como indicativos.
- El round-trip exacto se valido en 400 documentos; no hay garantia formal de comportamiento en entradas adversariales o binarias.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el LLM que lo combine puede imponer sus propias condiciones.
- La plantilla ChatML y los tokens de razonamiento (etiquetas think) deben alinearse con el formato de instruccion del LLM para evitar degradacion.
- Sin datos de latencia ni throughput de tokenizacion en produccion; conviene medir en el hardware objetivo antes de desplegar.
- Fecha de publicacion en Hugging Face (diciembre de 2026) y ausencia de descargas y likes: proyecto muy reciente, sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ypsilon-lab/shqip-tokenizer-48k
- Variante 16k: https://huggingface.co/ypsilon-lab/shqip-tokenizer-16k
- Variante 32k: https://huggingface.co/ypsilon-lab/shqip-tokenizer-32k
- Variante 64k: no disponible en la informacion proporcionada
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia albanesa: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
