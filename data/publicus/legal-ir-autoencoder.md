# Publicus/legal-ir-autoencoder

## Resumen

`Publicus/legal-ir-autoencoder` es un repositorio de autoencoders experimentales de la organización Publicus que emparejan texto legal del código de EE. UU. (U.S. Code, edición 119-102) con representaciones en Lean 4, dentro de una tarea de formalización automática restringida a una gramática de atribución y definición controlada. No es un modelo generativo de propósito general, sino un conjunto de checkpoints de tipo autoencoder que aprenden a codificar enunciados legales en términos de Lean 4 y a reconstruir el texto original a partir de esos términos, con verificación de pruebas asociada.

El repositorio (11,4 GB, safetensors) agrupa varias variantes: `graph-w24-s1729` para gramática de atribución, un modelo de definiciones de ancho 16 y ancho 32, y un modelo de cadenas ("chains"). Los materiales describen cifras concretas de cobertura: 771.908 fragmentos no vacíos del U.S. Code edición 119-102, con candidatos devueltos por índices para 688.559 (seis índices) o 694.872 (siete índices) de esos fragmentos, y reconstrucción exacta de 11.097 paquetes fuente en el diagnóstico restringido.

La relevancia es metodológica: muestra un enfoque verificable (Lean 4) para formalizar y auditar texto normativo, con guías de entrenamiento reproducible, hashes de pesos reproducidos en GB10 y clientes descargables. El autor advierte explícitamente de que la disponibilidad de candidatos no implica aplicabilidad jurídica ni resuelve interpretaciones en competencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder (decodificadores emparejados texto legal ↔ Lean 4); variantes `graph-w24-s1729`, definiciones ancho 16/32 y chains |
| Parametros totales | no disponible (el repo ocupa 11,4 GB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (operación por fragmento/paquete, no por ventana de chat) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (etiqueta `language: en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors; ejemplos y artefactos auxiliares en Lean 4 (`.lean`) y JSON |

## Arquitectura y entrenamiento

La arquitectura es un autoencoder con dos direcciones de decodificación: codifica texto legal en un término de Lean 4 bajo una gramática restringida (atribución o definición entrecomillada) y decodifica ese término de vuelta al texto original. Las variantes documentadas incluyen `graph-w24-s1729` (ancho 24, 1.729 pasos de cadena de inferencia según la nomenclatura), un modelo de definiciones de ancho 16 y otro de ancho 32, y un modelo de cadenas para pasajes con múltiples indicios modales (se menciona un pasaje de Title 2 con cinco indicios).

El entrenamiento se apoya en el dataset `Publicus/autoformalization-artifacts` y en el corpus del U.S. Code edición 119-102. La model card reporta 14 recetas de entrenamiento cuyos hashes de pesos se reproducen en una GB10, y un entrenamiento de 24 épocas (ancho 16) que reproduce las 434 lecturas de desarrollo bajo su gramática de definiciones entrecomilladas. En términos de eficiencia, el paso a formatos de grafo CUDA reduce el tiempo de 3.072 actualizaciones de 76,53 s a 7,24 s (mediana de tres ajustes emparejados) en una GB10. Los artefactos de verificación incluyen pruebas en Lean 4, caché de pruebas y reconstrucción de 144 módulos Lean.

## Capacidades

- Traducción texto legal → Lean 4 bajo gramática controlada (atribución y definición entrecomillada).
- Decodificación inversa Lean 4 → texto, con recuperación exacta del contexto en los casos reportados.
- Reconstrucción exacta de fragmentos: 11.097 paquetes fuente en el diagnóstico restringido, incluidos 3.756 ejemplos de TRAIN.
- Resolución de referencias mediante índices (seis o siete índices) que devuelven candidatos para 688.559 / 694.872 de 771.908 fragmentos no vacíos.
- Soporte de lecturas múltiples: el modelo de atribución conserva varias interpretaciones de instrucción; el de definiciones permite lectura opaca del cuerpo completo como un predicado.
- Inferencia por lotes y cliente descargable con reproducción de entrenamiento y decodificación inversa separada.
- Verificación de pruebas en Lean 4 y trazabilidad de cada ocurrencia a su grafo y pruebas.
- No soporta tool calling, agentes multi-paso, visión, audio ni conversación multi-turno; no es un modelo de chat.

## Casos de uso

- Formalización y auditoría de definiciones legales: el modelo de definiciones convierte un encabezado entrecomillado con su lectura en un predicado Lean 4 y permite auditar 932 predicciones y reconstruir 144 módulos Lean.
- Trazabilidad normativa: dado un fragmento del U.S. Code, los índices devuelven candidatos de definiciones relevantes (cobertura del 89,2 % con seis índices) para alimentar herramientas de consulta jurídica interna.
- Análisis de conflictos definicionales: las sondas de uso/definición del dataset permiten detectar conflictos aparentes y comprobar cómo cambian al fijar supuestos de activación.
- Prueba de concepto de formalización verificable: equipos de investigación pueden ejecutar las 14 recetas de entrenamiento y comprobar hashes de pesos en una GPU GB10, usando el repositorio como referencia reproducible.
- Detección de ambigüedad en pasajes con múltiples indicios modales: el modelo de cadenas compara la predicción directa (texto → Lean) con la inversa (Lean → texto) para señalar lecturas incompatibles; ejemplo documentado en un pasaje de Title 2 con cinco indicios.
- Extracción de contexto de una ocurrencia legal: el modelo de definiciones genera Lean en CUDA y recupera el contexto exacto para trazarlo hasta su grafo y sus pruebas.
- Integración en pipelines de análisis documental: la decodificación inversa desde archivos Lean permitiría reconstruir texto desde formalizaciones existentes y validar su fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de uso general (MMLU, HumanEval, GSM8K) en la información disponible. Los datos cuantitativos reportados son de reconstrucción y eficiencia:

| Metrica | Valor |
|---|---|
| Tiempo para 3.072 actualizaciones (GB10, mediana de 3 ajustes) | 7,24 s con grafo CUDA frente a 76,53 s en modo eager |
| Reconstrucción exacta en diagnóstico restringido (modelo de atribución con gramática) | 11.097 de 11.097 paquetes fuente (incluye 3.756 TRAIN) |
| Lecturas de desarrollo reproducidas (definiciones, ancho 16, 24 épocas) | 434 de 434 |
| Cobertura de candidatos en U.S. Code 119-102 (771.908 fragmentos no vacíos) | 688.559 con seis índices; 694.872 con siete índices |
| Ocurrencias fuente adicionales del lector de siete índices | 6.313 |
| Recetas de entrenamiento con hash de pesos reproducido en GB10 | 14 de 14 |
| Predicciones auditadas / módulos Lean reconstruidos (modelo de definiciones) | 932 / 144 |

## Requisitos de hardware

- El repositorio pesa 11,4 GB en safetensors, sin distribución de pesos por variante publicada; no se especifica VRAM por checkpoint.
- Los tiempos reportados se midieron en una GPU GB10 (NVIDIA), tanto para entrenamiento (14 recetas verificadas) como para inferencia con grafos CUDA.
- Se documentan rutas de ejecución en CUDA ("Generate Lean on CUDA", "Train and run the CUDA graph checkpoints"); no se mencionan backends alternativos como llama.cpp, Ollama o vLLM.
- No hay datos de latencia o throughput de inferencia más allá del tiempo de entrenamiento por actualizaciones.
- No se documenta compatibilidad con GPU de consumo (RTX 4090 u otras); el requisito de CUDA y el tamaño del repo sugieren hardware profesional, pero es una inferencia no confirmada en la información disponible.

## Comparativa con modelos similares

No disponible. No se describen en la información modelos comparables de autoencoders legales o de formalización U.S. Code → Lean 4.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegar en producción.
- Es un modelo experimental y de dominio muy restringido: traduce bajo gramáticas controladas (atribución, definiciones entrecomilladas, cadenas), no es un asistente jurídico general.
- El corpus es únicamente el U.S. Code edición 119-102 en inglés; no hay soporte multilingüe ni de otras jurisdicciones.
- La disponibilidad de candidatos (688.559–694.872 de 771.908 fragmentos) no equivale a aplicabilidad jurídica; el autor lo advierte explícitamente.
- La reconstrucción exacta del texto no resuelve interpretaciones en competencia: varias lecturas pueden ajustarse al mismo texto.
- Los casos no soportados se marcan en la guía de pruebas, pero existen "failed cases" documentados.
- Al ser un autoencoder, no hay garantía de generalización fuera del vocabulario y la gramática de entrenamiento; el uso como generador libre de Lean o de texto no está validado.
- Requiere verificación humana de cualquier salida con efecto jurídico; no se reportan evaluaciones de sesgo ni de robustez frente a entradas adversariales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Publicus/legal-ir-autoencoder
- Dataset de artefactos: https://huggingface.co/datasets/Publicus/autoformalization-artifacts
- Entrenamiento y ejecución de checkpoints con grafo CUDA: https://huggingface.co/Publicus/legal-ir-autoencoder/blob/543cc639cd26f1431e3b5f8ab23a0cde5454d99f/releases/uslm-119-102-files-v1/attribution/v1/graph/README.md
- Comparativa de checkpoints eager: https://huggingface.co/Publicus/legal-ir-autoencoder/blob/ad6de1d977af4c972cf64460858765b83621742d/releases/uslm-119-102-files-v1/attribution/v1/scale/README.md
- Ejecución texto legal → Lean 4 → texto en CUDA: https://huggingface.co/Publicus/legal-ir-autoencoder/blob/5b846726ce78ba5f4dee1329629c0d7dda90c9fd/releases/uslm-119-102-files-v1/attribution/v1/README.md
- Localización del texto original y pruebas: https://huggingface.co/datasets/Publicus/autoformalization-artifacts/blob/a06da5c98931fe320c24b94e52751c0f2892a670/releases/uslm-119-102-files-v1/attribution/v1/README.md
- Ejemplo Lean autocontenido: https://huggingface.co/Publicus/legal-ir-autoencoder/blob/8970a6da011d3f9a9310d6f618e0c729777e1c8d/releases/uslm-119-102-files-v1/attribution/v1/examples/Tomato.lean
- Recetas de entrenamiento y verificación de hashes: https://huggingface.co/Publicus/legal-ir-autoencoder/blob/79e53d0115d244fa666e9836553860184cbdb514/releases/uslm-119-102-files-v1/attribution/v1/replay/verification.json
- Sondas de definición y uso: https://huggingface.co/datasets/Publicus/autoformalization-artifacts/blob/0d3fda67f75f2225b19f8e55a81532e42eef1485/releases/uslm-119-102-files-v1/definitions/v1/uses/README.md
- Generación de Lean y recuperación de contexto: https://huggingface.co/Publicus/legal-ir-autoencoder/blob/ab1d9a76a8eb469188ed29a915bae37da656a511/releases/uslm-119-102-files-v1/definitions/v1/context/README.md
- Trazado de ocurrencias a grafo y pruebas: https://huggingface.co/datasets/Publicus/autoformalization-artifacts/blob/54400cef6b0c4059dc0c73ca510926f2857c5532/releases/uslm-119-102-files-v1/definitions/v1/context/README.md
- Archivo Lean generado (contexto): https://huggingface.co/datasets/Publicus/autoformalization-artifacts/blob/375341268e399666cb91d797a6f14cd5543cef89/releases/uslm-119-102-files-v1/definitions/v1/context/examples/Fruit.lean
- Entrenamiento y ejecución del modelo de definiciones: https://huggingface.co/Publicus/legal-ir-autoencoder/blob/ccb70b1498901207bc5afca16798ec259e3a02ae/releases/uslm-119-102-files-v1/definitions/v1/README.md
- Auditoría de predicciones y módulos Lean: https://huggingface.co/datasets/Publicus/autoformalization-artifacts/blob/19c6951b0d7e8454e301a37f90e92a2c419239a9/releases/uslm-119-102-files-v1/definitions/v1/README.md
- Ejemplo Fruit.lean: https://huggingface.co/datasets/Publicus/autoformalization-artifacts/blob/25e7ea4b0cbd2770e5e90d80c3802533378f9f26/releases/uslm-119-102-files-v1/definitions/v1/examples/Fruit.lean
- Modelo de cadenas (generación y reconstrucción de pasaje): https://huggingface.co/Publicus/legal-ir-autoencoder/blob/56bda89e9a0740caf26c352b50549b0defde738b/releases/uslm-119-102-files-v1/chains/v1/README.md
- Pruebas del modelo de cadenas: https://huggingface.co/datasets/Publicus/autoformalization-artifacts/blob/63c5a26d951af155faa5073185057a0c1d55480b/releases/uslm-119-102-files-v1/chains/v1/README.md
- Ejemplo Lean del modelo de cadenas: https://huggingface.co/datasets/Publicus/autoformalization-artifacts/blob/a3f239988746c5e0af50f978d0c75580c43494f5/releases/uslm-119-102-files-v1/chains/v1/examples/Five.lean
- Pasaje de Title 2: https://huggingface.co/datasets/Publicus/autoformalization-artifacts/blob/a3f239988746c5e0af50f978d0c75580c43494f5/releases/uslm-119-102-files-v1/chains/v1/examples/Wording.txt
- Predicción bidireccional del modelo de cadenas: https://huggingface.co/Publicus/legal-ir-autoencoder/blob/b50d8d78e5362178ce86601d57721af6fda29d81/releases/uslm-119-102-files-v1/chains/v1/examples/from-text.json
