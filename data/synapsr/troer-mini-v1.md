# Synapsr/troer-mini-v1

## Resumen

Troer Mini v1 es un adaptador LoRA para traducción automática entre bretón (en sus variedades peurunvan, oral/KLT y vannetais o gwenedeg) y gallo, por un lado, y francés por el otro. Lo desarrolla Synapsr dentro de su familia de modelos de traducción Troer (del bretón «traductor»), y se presenta como la versión de producción recomendada v1.0.0. El modelo parte de Qwen3-4B-Instruct-2507 en cuantización 4-bit de MLX y añade un adaptador QLoRA de rango 8 sobre 16 capas, con un tamaño de solo 29,38 MB, lo que lo hace apto para ejecución en dispositivo sobre Apple Silicon.

El problema que aborda es la traducción de lenguas celtas y romances minoritarias con muy pocos recursos, donde los modelos generalistas fallan sistemáticamente en fenómenos gramaticales específicos como las mutaciones consonánticas iniciales del bretón (kemmadurioù), la alomorfia del artículo (ar/an/al, ur/un/ul) y los calcos preposicionales del francés. El adaptador se entrena sobre un currículo multidiálecto sin fuga de datos y se evalúa con la suite auditada BrezhBench v1.

La relevancia actual reside en su licencia Apache 2.0 íntegra, su reducido tamaño y su enfoque en variedades dialectales habitualmente ignoradas (vannetais, gallo de Alta Bretaña, bretón oral de radio). Con decodificación asistida por RAG dialectal y TEaR alcanza 30,45 chrF++ y 10,36 BLEU, frente a 17,18 y 3,72 del modelo base en zero-shot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-4B-Instruct (4-bit MLX) + adaptador QLoRA (rango 8, 16 capas) |
| Parámetros totales | 4B (modelo base); adaptador de 29,38 MB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (MLX); adaptador en safetensors |
| Idiomas soportados | bretón peurunvan (br), bretón oral/KLT, vannetais (gwenedeg), gallo, francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | adapters.safetensors (MLX LoRA) sobre base MLX 4-bit |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA de rango 8 aplicado sobre 16 capas del transformer Qwen3-4B-Instruct-2507 en cuantización 4-bit de MLX (mlx-community/Qwen3-4B-Instruct-2507-4bit). El entrenamiento se realizó con MLX QLoRA con escala 2,5, 240 pasos, decaimiento coseno con tasa de aprendizaje 1,5e-4 y pérdida enmascarada por prompt. El corpus de entrenamiento es un currículo multidiálecto sin fuga de datos compuesto por 8.677 secuencias en formato ChatML que cubren 19.061 pares bidireccionales: 7.997 pares peurunvan verificados con SymbolicVerifier, 4.992 de bretón oral/KLT, 3.496 de vannetais gwenedeg y 2.576 de gallo.

La innovación técnica destacable es la verificación simbólica de la gramática durante el entrenamiento (SymbolicVerifier), que comprueba mutaciones, artículos y calcos, y la evaluación con la suite BrezhBench v1, auditada con cero solapamiento exacto y cero solapamiento difuso (>=85) respecto a los datos de entrenamiento. La decodificación recomendada combina RAG dialectal y TEaR para maximizar la fidelidad gramatical.

## Capacidades

- Traducción bidireccional bretón ↔ francés y gallo ↔ francés.
- Cobertura de variedades dialectales: peurunvan estándar, bretón oral de radio/KLT, vannetais (gwenedeg) y gallo de Alta Bretaña.
- Fidelidad gramatical simbólica del 97,18 % con cero errores de mutación, artículo, calco preposicional y fuga de francés en la configuración recomendada.
- Precisión del 75,0 % en terminología y topónimos bretones.
- Manejo correcto de mutaciones consonánticas iniciales (38,06 chrF++ en el track específico).
- Generación de texto multilingüe heredada del modelo base Qwen3-4B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no validado específicamente para traducción).
- Capacidades de razonamiento multi-paso heredadas del modelo base.

## Casos de uso

- Traducción de prensa y medios locales: el modelo traduce artículos periodísticos en bretón peurunvan a francés manteniendo la terminología y los topónimos, gracias a su 75 % de acierto terminológico y a la fidelidad de mutaciones y artículos.
- Subtitulado y transcripción de radio bretona: el track oral/KLT del entrenamiento permite procesar emisiones de Radio Breizh con idioms hablados y terminología cultural, integrándose en un pipeline de subtitulado automático.
- Localización de aplicaciones y webs institucionales: con licencia Apache 2.0 y un adaptador de 29 MB, se puede desplegar en servidores modestos o en dispositivo para traducir interfaces y contenidos al bretón estándar y al gallo.
- Digitalización de patrimonio documental: traducción de textos vannetais (gwenedeg) y gallo de Alta Bretaña a francés para archivos y bibliotecas, variedades que los modelos generalistas no cubren.
- Asistencia a la enseñanza de lenguas minoritarias: generación de ejercicios y correcciones bilingües con control de mutaciones y artículos, útil en plataformas educativas de bretón y gallo.
- Traducción en dispositivo para aplicaciones móviles: al ejecutarse con MLX sobre Apple Silicon con 8 GB o más de RAM unificada, permite traducción sin conexión en apps de iOS y macOS.
- Investigación en lingüística computacional: banco de pruebas para estudiar el efecto de RAG dialectal y TEaR sobre lenguas de bajos recursos, con una suite de evaluación auditada y sin fuga.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre BrezhBench v1 (48 ítems, 6 tracks, cero fuga de datos). M/A/C/L = recuento de defectos de mutación / artículo / calco preposicional / fuga de francés (menor es mejor).

| Sistema | chrF++ | BLEU | Fidelidad simbólica | Errores M/A/C/L | TermHit | Latencia media (M2) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-4B-Instruct-4bit (base zero-shot) | 17,18 | 3,72 | 74,00 | 4/7/0/17 | 0,0 % | 1,05 s |
| Troer Mini v1 (adaptador zero-shot) | 16,70 | 0,69 | 83,77 | 0/4/0/7 | 0,0 % | 1,41 s |
| Troer Mini v1 + RAG dialectal + TEaR (recomendado) | 30,45 | 10,36 | 97,18 | 0/0/0/0 | 75,0 % | 2,98 s |

Desglose por track de la configuración recomendada:

| Track | chrF++ |
|---|---:|
| Peurunvan (estándar) | 27,84 |
| Mutaciones y sintaxis | 38,06 |
| Oral radio / KLT | 20,01 |
| Vannetais (gwenedeg) | 18,20 |
| Terminología y topónimos | 42,01 |
| Gallo (Alta Bretaña) | 39,24 |

## Requisitos de hardware

- VRAM/RAM unificada: el modelo base en 4-bit MLX requiere aproximadamente 2,5-3 GB; con 8 GB de RAM unificada es suficiente según el autor.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) por el runtime MLX; el adaptador es específico de MLX, no de CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con 8 GB o más de memoria unificada; no está pensado para GPUs NVIDIA consumer por la dependencia de MLX.
- Opciones de despliegue: mlx-lm (runtime nativo del adaptador); para otras plataformas habría que convertir el adaptador a otro formato, no documentado.
- Latencia: 1,41 s por frase en zero-shot y 2,98 s por frase con RAG dialectal y TEaR sobre Apple M2.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Troer Mini v1 | 4B + LoRA (29 MB) | no disponible | Traducción bretón/gallo ↔ francés | Apache 2.0 | Hugging Face, MLX |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Modelo generalista multilingüe | Apache 2.0 | Hugging Face |
| Modelos NLLB de Meta | 600M-54B | 512 tokens | Traducción multilingüe general | CC-BY-NC (no comercial) | Hugging Face |

Frente al modelo base, Troer Mini v1 mejora chrF++ de 17,18 a 30,45 y BLEU de 3,72 a 10,36 en la configuración recomendada, con fidelidad simbólica del 97,18 % frente al 74,00 %. Frente a NLLB, la ventaja es la licencia Apache 2.0 y la cobertura dialectal específica del bretón y el gallo, aunque no se dispone de comparación directa en BrezhBench.

## Limitaciones y advertencias

- El adaptador es específico de MLX y del modelo base en 4-bit; no es directamente portable a otros runtimes sin conversión.
- El rendimiento zero-shot del adaptador es inferior al del modelo base en chrF++ (16,70 frente a 17,18) y muy inferior en BLEU (0,69 frente a 3,72); el salto de calidad requiere la configuración con RAG dialectal y TEaR.
- El track de vannetais (18,20 chrF++) y el de bretón oral (20,01 chrF++) son los más débiles, lo que refleja menor cobertura de datos en esas variedades.
- El conjunto de evaluación es pequeño (48 ítems), por lo que los resultados tienen alta varianza y no están verificados de forma independiente (verified: false).
- Riesgo de alucinación y de fuga de francés en textos largos o fuera de dominio, aunque el entrenamiento la penaliza explícitamente.
- Sesgos potenciales hacia el bretón peurunvan estándar y hacia el registro periodístico, con menor representación de registros coloquiales o técnicos.
- Licencia Apache 2.0 permite uso comercial y redistribución, pero se debe conservar el aviso de licencia y atribuir al autor original.
- No se documentan capacidades de contexto largo ni de tool calling validadas para la tarea de traducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-mini-v1
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del autor: https://huggingface.co/Synapsr
- Repositorio de archivos (tag v1.0.0): https://huggingface.co/Synapsr/troer-mini-v1/tree/v1.0.0
