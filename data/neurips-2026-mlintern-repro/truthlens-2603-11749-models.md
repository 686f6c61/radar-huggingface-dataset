# Neurips-2026-MLIntern-Repro/truthlens-2603.11749-models

## Resumen

TruthLens checkpoints es un conjunto de 40 ficheros safetensors publicados por el usuario Neurips-2026-MLIntern-Repro como reproduccion de la Tabla 1 del articulo arXiv 2603.11749 (TruthLens). No se trata de un modelo unico, sino de una coleccion de checkpoints de un GPT a nivel de caracter, adaptado del codigo MIT de Konstantin Krestnikov, que cubre 32 celdas experimentales de la Tabla 1 (anchos de 3,5M, 12M, 26M y 86M parametros; condiciones coherent y random; semillas 42 a 45), una repeticion computacional y ocho ajustes de flujo independiente.

El objetivo declarado es la reproducibilidad: permitir volver a puntuar los soportes de evaluacion publicados del articulo original. La model card es explicita al senalar que estos modelos no estan validados para generacion abierta, factualidad ni seguridad. Por tanto, su interes es fundamentalmente metodologico y de auditoria cientifica, no de aplicacion en producto.

La relevancia actual radica en que ejemplifica una practica creciente en ML: publicar artefactos de reproduccion con procedencia verificable (manifest.json con SHA-256 de cada peso, comprobacion de identidad byte a byte con los originales) y en formato seguro (safetensors en lugar de pickle). El contexto maximo es de 256 tokens, lo que confina su uso a tareas de clasificacion o puntuacion de secuencias cortas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT a nivel de caracter (adaptacion del codigo MIT de Konstantin Krestnikov) |
| Parametros totales | Cuatro anchos: 3,5M, 12M, 26M y 86M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precision original) |
| Idiomas soportados | no disponible (tokenizacion a nivel de caracter, sin idiomas declarados) |
| Licencia | MIT (pesos, manifest.json, tokenizer.json y codigo en code/); CC BY 4.0 para la model card y provenance/ |
| Formato de pesos | safetensors (40 ficheros, nombrados con el SHA-256 del model_final.pt original) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only a nivel de caracter, con un vocabulario derivado de tokenizer.json y una ventana de contexto fija de 256 tokens. El repositorio contiene 40 checkpoints que cubren cuatro escalas de anchura (3,5M, 12M, 26M y 86M parametros), dos condiciones de datos (coherent y random) y cuatro semillas (42 a 45), lo que permite analizar la varianza entre semillas y el efecto de datos sinteticos coherentes frente a aleatorios.

Los datos de entrenamiento proceden del generador MIT del autor original (corpus sintetico), aunque la model card no detalla el numero de tokens ni la composicion exacta del dataset. No se menciona RLHF, DPO ni ninguna fase de alineacion. La innovacion tecnica principal no esta en el modelo sino en el pipeline de publicacion: conversion de torch.load(weights_only=True) a safetensors.save_file, verificacion de igualdad tensorial y de identidad byte a byte con el weight_sha256 comprometido para los 40 ficheros, y un manifest.json que mapea cada identidad a su anchura, semilla, condicion, cohorte y hashes. Los estados del optimizador y los ficheros pickle .pt originales no se distribuyen.

## Capacidades

- Generacion de texto a nivel de caracter sobre secuencias de hasta 256 tokens.
- Puntuacion y re-scoring de soportes de evaluacion del articulo TruthLens (uso previsto declarado).
- Analisis de robustez y varianza entre semillas gracias a los 40 checkpoints con identidades diferenciadas.
- Estudio del efecto de datos sinteticos coherentes frente a aleatorios en el aprendizaje.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara capacidad multilingue explicita; el nivel de caracter no impone un vocabulario por idioma.
- No se declara modo thinking, vision ni audio.

## Casos de uso

- Auditoria de reproducibilidad: descargar el repositorio, validar tamanos y SHA-256 contra manifest.json y re-puntuar los soportes de evaluacion publicados para comprobar que los resultados de la Tabla 1 se replican.
- Estudio de escalado en modelos diminutos: comparar los cuatro anchos (3,5M, 12M, 26M, 86M) sobre la misma tarea para trazar curvas de rendimiento frente a parametros con bajo coste computacional.
- Analisis de varianza entre semillas: entrenar o evaluar las semillas 42 a 45 para cuantificar la dispersion de resultados y estimar intervalos de confianza en experimentos de juguete.
- Investigacion sobre datos sinteticos: contrastar las condiciones coherent y random para medir cuanto aporta la estructura del corpus sintetico frente a ruido en un regimen de datos controlado.
- Docencia y formacion: usar los checkpoints de 3,5M y 12M como ejemplo didactico de GPT a nivel de caracter, con contexto corto y requisitos de hardware minimos.
- Verificacion de pipelines de conversion: emplear los ficheros y provenance/safetensors-rebuild.json como caso de prueba para validar herramientas propias de conversion de pickle a safetensors y de comprobacion de hashes.
- Pruebas de infraestructura de evaluacion: integrar el loader (que valida tamano y SHA-256 antes de cargar) en un sistema de evaluacion para probar mecanismos de integridad de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia la Tabla 1 del articulo arXiv 2603.11749 como objetivo de reproduccion, sin incluir cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el checkpoint de 86M en fp32 (unos 344 MB solo de pesos) y del orden de decenas de MB para el de 3,5M; el repositorio completo ocupa 6,8 GB en disco.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o incluso una GTX 1650 cubren de sobra los cuatro anchos.
- Cabe en GPU consumer: si, en todas las gamas actuales, y tambien en CPU para inferencia de secuencias cortas.
- Opciones de despliegue: carga directa con PyTorch y safetensors; el pipeline text-generation de Hugging Face es compatible a nivel de metadatos, aunque el modelo no esta pensado para generacion abierta. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; con contexto de 256 tokens y modelos de menos de 100M de parametros se espera latencia de milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Nivel | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TruthLens checkpoints (este) | 3,5M a 86M | 256 tokens | Caracter | MIT | Hugging Face, 40 safetensors |
| GPT-2 small | 124M | 1024 tokens | Subpalabra (BPE) | MIT | Hugging Face, ampliamente desplegado |
| TinyStories-1M (variantes) | ~1M a 33M | 512-1024 tokens | Subpalabra | MIT/Apache-2.0 segun variante | Hugging Face |
| nanoGPT (checkpoints de referencia) | 10M a 124M | 256-1024 tokens | Caracter o BPE | MIT | GitHub y Hugging Face |

La comparativa es aproximada: no hay benchmarks publicados para TruthLens que permitan contrastar rendimiento con estas alternativas. La diferencia principal es el proposito (reproduccion de un articulo concreto) y el nivel de caracter con contexto muy corto.

## Limitaciones y advertencias

- No validado para generacion abierta, factualidad ni seguridad; la model card lo declara explicitamente.
- Contexto de solo 256 tokens, insuficiente para practicamente cualquier tarea de produccion con documentos o dialogos largos.
- Tokenizacion a nivel de caracter: sin vocabulario subpalabra, la eficiencia y la calidad en texto real son limitadas.
- Entrenado sobre datos sinteticos de un generador concreto; probable sesgo hacia las distribuciones de ese generador y escasa generalizacion.
- Riesgo alto de alucinacion y de texto incoherente fuera del dominio de evaluacion previsto.
- No se distribuyen estados del optimizador ni los .pt originales, lo que impide reanudar entrenamientos desde estos checkpoints.
- La licencia MIT cubre pesos y codigo, pero el material de terceros (arquitectura y receta de Krestnikov, corpus del generador) conserva su propia licencia y no concede derechos adicionales; conviene revisar THIRD_PARTY_NOTICES.md antes de un uso comercial.
- La model card y provenance/ estan bajo CC BY 4.0, distinta de la licencia de los pesos.
- Repositorio con 0 descargas y 0 likes: sin validacion externa ni comunidad que reporte incidencias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/truthlens-2603.11749-models
- Space asociado (instrucciones en docs/JUDGE.md): https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/truthlens-2603.11749
- Articulo de referencia: arXiv 2603.11749 (TruthLens)
- Codigo upstream de la arquitectura y receta de entrenamiento: repositorio MIT de Konstantin Krestnikov (referenciado en LICENSES/KRESTNIKOV-MIT.txt)
