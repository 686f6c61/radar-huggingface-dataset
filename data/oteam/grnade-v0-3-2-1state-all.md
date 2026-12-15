# oteam/grnade-v0.3.2-1state-all

## Resumen

gRNAde es un modelo de aprendizaje profundo geometrico disenado para el diseno inverso de ARN (RNA inverse folding): dada una o varias conformaciones 3D de la columna vertebral de una molecula de ARN, predice la secuencia de nucleotidos que la adopta. El modelo original fue desarrollado por Chaitanya K. Joshi y colaboradores (arXiv:2305.14749), y esta variante concreta (`oteam/grnade-v0.3.2-1state-all`) es una implementacion no oficial publicada por el equipo OFoldX dentro de la libreria `ofoldx`, orientada a la integracion practica del modelo en pipelines de diseno de ARN.

La arquitectura combina un codificador de perceptron vectorial geometrico (GVP) con un decodificador autorregresivo de nucleotidos. La version v0.3.2 utiliza un grafo espacial sin canales de secuencia ni de pares de bases, a diferencia de la v1 que si incorpora orden de secuencia y pares de bases de estructura secundaria. Con 2,157 millones de parametros (2.157 M), el modelo es compacto y esta pensado para ejecutarse en GPU de consumo, lo que lo hace relevante para laboratorios de biologia computacional con recursos limitados.

La variante `1state-all` esta entrenada para operar con una unica conformacion de entrada. La relevancia actual del modelo radica en que permite disenar secuencias de ARN compatibles con estructuras 3D definidas, una tarea clave en el diseno de riboswitches, aptameros y otras moleculas de ARN funcional, y su licencia AGPL-3.0 lo hace atractivo para proyectos de codigo abierto, aunque con restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GVP encoder (4 bloques) + autoregressive nucleotide decoder (4 bloques) |
| Parametros totales | 2.157 M (2,157,052) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | No aplica (modelo de biologia estructural, no de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Tarea | RNA inverse folding / diseno de secuencia de ARN |
| Conformaciones de entrada | 1 estado (`1state`) |
| Canales de entrada (edges) | 131 |
| Node scalar / vector size | 128 / 16 |
| Edge scalar / vector size | 64 / 4 |
| Libreria | ofoldx |
| Pipeline tag | other |

## Arquitectura y entrenamiento

gRNAde emplea un codificador de red neuronal geometrica basado en GVP (Geometric Vector Perceptron) que procesa grafos de ARN en 3D. El grafo v0.3.2 utiliza geometria espacial sin canales de secuencia ni de pares de bases, lo que lo diferencia de la version v1 (que si incorpora orden de secuencia, pares de bases de estructura secundaria y geometria opcional de P, C4' y nitrogenos de base). El codificador tiene 4 bloques con un tamano de nodo de 128 escalares y 16 vectores, y un tamano de arista de 64 escalares y 4 vectores, con 131 canales de entrada en las aristas. El decodificador autorregresivo de 4 bloques genera la secuencia de nucleotidos de forma secuencial condicionada por la representacion estructural.

El entrenamiento se realiza mediante recuperacion autorregresiva de identidades de nucleotidos a partir del contexto estructural, con un valor de label smoothing de 0.05. Los datos de entrenamiento provienen del dataset RNASolo de los autores originales, que contiene estructuras de ARN del Protein Data Bank con resolucion de 4 A o mejor y fecha de corte 31 de octubre de 2023. La libreria `ofoldx` proporciona la clase `GrnadeLoss` para entrenamiento y fine-tuning. No se dispone de informacion sobre el numero exacto de tokens ni sobre si se aplico RLHF o DPO (no aplica en este dominio).

## Capacidades

- Diseno inverso de ARN: predice secuencias de nucleotidos compatibles con una conformacion 3D de la columna vertebral.
- Condicionado por estructura secundaria: acepta una cadena en formato dot-bracket para guiar el diseno.
- Generacion de multiples candidatos: permite muestrear varias secuencias con control de temperatura (`num_candidates`, `temperature`).
- Diseno multi-conformacion: la arquitectura soporta multiples estados alineados (esta variante concreta es de 1 estado, pero existen variantes de 2, 3 y 5 estados).
- Puntuacion de secuencias: cada candidato incluye puntuaciones nombradas de la secuencia disenada.
- Seleccion de cadena: soporta `instance_id` para estructuras con multiples instancias de ARN.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Diseno de aptameros de ARN: dado un modelo 3D de un aptamero unido a un ligando, el modelo genera secuencias candidatas que estabilizan la conformacion deseada, acelerando el cribado experimental.
- Diseno de riboswitches: a partir de la estructura 3D del estado abierto o cerrado, se generan secuencias que adoptan la conformacion funcional, util en biologia sintetica.
- Ingenieria de ARN no codificante: rediseno de secuencias de ARN largas no codificantes conservando su plegamiento 3D, para estudios de funcion o estabilidad.
- Pipeline de diseno computacional en laboratorio: integracion del modelo via `ofoldx.pipeline("design", ...)` en flujos automatizados que leen estructuras `.cif` y generan candidatos con puntuaciones para priorizacion experimental.
- Fine-tuning para dianas especificas: uso de `GrnadeLoss` y el dataset RNASolo para adaptar el modelo a familias de ARN concretas con datos propios.
- Investigacion en diseno generativo de ARN: base para experimentos de diseno multi-estado (usando las variantes de 2, 3 o 5 estados) que buscan secuencias compatibles con varias conformaciones.
- Validacion de disenos estructurales: uso del modelo como filtro para evaluar si una secuencia propuesta es compatible con una estructura 3D dada, comparando la recuperacion de identidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 2.157 M de parametros en safetensors (aproximadamente 8-9 MB en fp32), la inferencia cabe holgadamente en cualquier GPU con 4 GB o mas de VRAM; no se dispone de cifras oficiales de consumo.
- GPU recomendadas: cualquier GPU moderna con soporte CUDA; el modelo es lo suficientemente pequeno para ejecutarse en GPU de consumo como RTX 3060, RTX 4090 o incluso en CPU para inferencia puntual.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer con al menos 4 GB de VRAM.
- Opciones de despliegue: la libreria oficial es `ofoldx` (`pip install ofoldx`); no se dispone de soporte documentado para vLLM, llama.cpp, Ollama o TGI (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Conformaciones | Contexto / estructura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/grnade-v0.3.2-1state-all | 2.157 M | 1 estado | Grafo espacial sin canales de secuencia ni pares de bases | AGPL-3.0 | Hugging Face (13 descargas) |
| oteam/grnade (v1) | 2.157 M | 1 estado | Grafo con orden de secuencia, pares de bases y geometria P/C4'/N | AGPL-3.0 | Hugging Face |
| oteam/grnade-v0.3.2-3state-all | 2.157 M | 3 estados | Grafo espacial, multi-conformacion | AGPL-3.0 | Hugging Face |
| gRNAde oficial (chaitjo/geometric-rna-design) | No disponible | Multiples | Implementacion de referencia del paper | No disponible | GitHub |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo OFoldX no es el autor original de gRNAde; la model card ha sido redactada por OFoldX y no por los autores del paper.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos propietarios requiere evaluacion legal y, en muchos casos, liberar el codigo derivado.
- Dependencia de la libreria `ofoldx`: el modelo no es directamente portable a otros frameworks sin adaptacion.
- Requiere estructura 3D de entrada: no funciona sin una conformacion de columna vertebral valida en formato `.cif`.
- Esta variante es de 1 estado: no aprovecha el diseno multi-conformacion, que requiere las variantes de 2, 3 o 5 estados.
- Datos de entrenamiento limitados al PDB con corte de octubre de 2023 y resolucion de 4 A o mejor; estructuras de menor resolucion o posteriores al corte no estan cubiertas.
- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento real no puede verificarse.
- Riesgo de sobreajuste a las estructuras del dataset RNASolo; el diseno en familias de ARN poco representadas puede degradarse.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni capacidades multilingues.
- El numero de descargas (13) y likes (0) sugiere una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-1state-all
- Paper original: https://arxiv.org/abs/2305.14749
- Paper bioRxiv (2025): https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Repositorio oficial: https://github.com/chaitjo/geometric-rna-design
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Dataset RNASolo: https://huggingface.co/datasets/chaitjo/gRNAde_datasets
- Variante v1: https://huggingface.co/oteam/grnade
- Variante ODesign: https://huggingface.co/oteam/grnade-odesign
