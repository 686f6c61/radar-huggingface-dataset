# oteam/grnade-v0.3.2-3state-das

## Resumen

grnade-v0.3.2-3state-das es una implementación no oficial de gRNAde, un modelo de aprendizaje profundo geométrico para el diseño inverso de secuencias de ARN (RNA inverse folding) a partir de una o varias conformaciones tridimensionales de la estructura del esqueleto. Lo publica el equipo OFoldX (oteam) en Hugging Face, partiendo del trabajo original de Chaitanya K. Joshi et al. (arXiv:2305.14749) y de su repositorio oficial chaitjo/geometric-rna-design.

El modelo resuelve el problema de, dada la geometría 3D de un esqueleto de ARN (y opcionalmente su estructura secundaria en notación dot-bracket), generar secuencias de nucleótidos compatibles con esa conformación. La variante v0.3.2-3state-das está entrenada para condicionarse en tres estados conformacionales alineados de la misma molécula de ARN, lo que permite diseñar secuencias que estabilicen múltiples conformaciones (por ejemplo, estados abierto y cerrado de un riboswitch).

Arquitectónicamente es un modelo pequeño (2,157 millones de parámetros, según metadatos del Hub y la tabla de especificaciones de la model card) basado en un codificador GVP (geometric-vector perceptron) de 4 bloques y un decodificador autorregresivo de nucleótidos de 4 bloques. Se distribuye con licencia AGPL-3.0 y depende de la librería ofoldx para su uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador GVP multi-conformación (4 bloques) + decodificador autorregresivo de nucleótidos (4 bloques) |
| Parámetros totales | 2.157.052 (2,157 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

gRNAde emplea un codificador de perceptrón vectorial geométrico (GVP) que combina una o varias conformaciones alineadas antes de predecir las identidades de los nucleótidos, seguido de un decodificador autorregresivo de secuencia de ARN. La variante v0.3.2 utiliza un grafo espacial sin canales de secuencia ni de pares de bases en las aristas (131 canales de entrada en aristas), a diferencia de la v1, que incorpora orden de secuencia, pares de bases explícitos de estructura secundaria y geometría opcional de P, C4' y nitrógenos de base (132 canales). Ambas variantes tienen 4 bloques de codificador y 4 de decodificador, con tamaño de nodo 128 escalar / 16 vectorial y de arista 64 escalar / 4 vectorial.

El entrenamiento se realiza como recuperación autorregresiva de secuencia de ARN a partir del contexto estructural, con un valor de label smoothing de 0,05. Los datos provienen del conjunto RNASolo de los autores originales, que contiene estructuras de ARN del Protein Data Bank con resolución de 4 Å o mejor y fecha de corte del 31 de octubre de 2023. La model card no detalla el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO (en un modelo de diseño biológico estos mecanismos no son habituales).

## Capacidades

- Diseño inverso de secuencias de ARN a partir de una conformación 3D del esqueleto.
- Diseño multi-conformación: condiciona una única secuencia a varias conformaciones alineadas de la misma molécula (variante de 3 estados).
- Uso de estructura secundaria en notación dot-bracket como restricción adicional.
- Generación de múltiples candidatos con control de temperatura (parámetro `temperature`) y número de candidatos (`num_candidates`).
- Puntuaciones por secuencia devueltas junto a cada candidato diseñado.
- Soporte para cadenas concretas mediante `instance_id` en estructuras con varias instancias de ARN.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbólico, no soporta tool calling ni agentes.

## Casos de uso

- Diseño de riboswitches y sensores de ARN: la variante de 3 estados permite generar secuencias compatibles simultáneamente con conformaciones abierta y cerrada, útil para ingeniería de elementos reguladores que alternan entre estados.
- Diseño de aptámeros y ARN funcionales: dada una estructura 3D objetivo (por ejemplo, un bolsillo de unión a ligando), el modelo propone secuencias que adoptan esa geometría, acelerando el cribado experimental.
- Ingeniería de ARN terapéutico: generación de candidatos de secuencia para ARN mensajeros o ARN no codificantes con plegamientos definidos, como paso previo a la síntesis y validación in vitro.
- Rediseño de motivos estructurales conservados: partiendo de una estructura del PDB, el modelo propone secuencias alternativas que mantienen el pliegue, útil para estudios de estabilidad o para evitar motivos inmunogénicos.
- Integración en pipelines de diseño computacional: la API de ofoldx permite encadenar el diseño con herramientas de plegamiento (por ejemplo, predicción de estructura) para filtrar candidatos antes de la síntesis.
- Docencia e investigación en biología estructural: el modelo es pequeño (2,157 M de parámetros) y sirve para experimentar con aprendizaje geométrico aplicado a ARN sin grandes requisitos de cómputo.
- Análisis de plasticidad conformacional: al condicionar sobre múltiples estados, permite explorar qué secuencias acomodan mejor distintas conformaciones de una misma molécula.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 2,157 M de parámetros y pesos en safetensors, el modelo es pequeño y cabe holgadamente en GPUs de consumo, aunque no se detallan cifras exactas.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con varios GB de VRAM debería ser suficiente, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo (2,157 M de parámetros), aunque no hay confirmación explícita en la model card.
- Opciones de despliegue: la librería ofoldx (`pip install ofoldx`), con pipeline `ofoldx.pipeline("design", model="oteam/grnade")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo biológico).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/grnade-v0.3.2-3state-das | 2,157 M | No disponible | Diseño inverso de ARN (3 estados) | AGPL-3.0 | Hugging Face (oteam) |
| oteam/grnade-v0.3.2-1state-all | 2,157 M | No disponible | Diseño inverso de ARN (1 estado) | AGPL-3.0 | Hugging Face (oteam) |
| oteam/grnade (v1) | 2,157 M | No disponible | Diseño inverso de ARN (v1) | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde oficial (chaitjo/geometric-rna-design) | No disponible | No disponible | Diseño inverso de ARN | No disponible | GitHub oficial |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de gRNAde no escribió esta ficha y que se trata de una implementación no oficial de OFoldX; conviene validar los resultados frente al repositorio oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos derivados puede requerir liberar el código fuente, lo que es un caveat importante para producción.
- Dependencia de la librería ofoldx: el modelo no funciona sin esa dependencia, lo que limita la portabilidad frente a formatos estándar.
- Requiere estructuras 3D alineadas: en la variante multi-estado, las conformaciones deben contener la misma secuencia de ARN y estar alineadas; la primera es el objetivo de diseño y las posteriores aportan contexto estructural.
- Sin datos de benchmarks ni de sesgos: no se han publicado métricas de rendimiento ni análisis de sesgos en la información disponible.
- Modelo de dominio específico: no es un modelo de lenguaje general; no debe usarse para tareas de texto, código o conversación.
- Número de descargas muy bajo (10) y sin likes: la adopción y validación comunitaria son limitadas en el momento de la consulta.
- Riesgo de alucinación estructural: como todo modelo de diseño inverso, las secuencias generadas pueden no plegarse como se espera; se recomienda validación experimental o con predictores de estructura independientes.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-3state-das
- Paper original (gRNAde): https://arxiv.org/abs/2305.14749
- Paper bioRxiv (Generative inverse design of RNA structure and function with gRNAde): https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Repositorio oficial: https://github.com/chaitjo/geometric-rna-design
- Código en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Librería ofoldx: https://ofoldx.valtech.ai/
- Dataset RNASolo: https://huggingface.co/datasets/chaitjo/gRNAde_datasets
- Variante v1: https://huggingface.co/oteam/grnade
- Variante v1 con ODesign: https://huggingface.co/oteam/grnade-odesign
- Variante 1 estado (all): https://huggingface.co/oteam/grnade-v0.3.2-1state-all
- Variante 1 estado (das): https://huggingface.co/oteam/grnade-v0.3.2-1state-das
- Variante 1 estado (multi): https://huggingface.co/oteam/grnade-v0.3.2-1state-multi
- Variante 2 estados (all): https://huggingface.co/oteam/grnade-v0.3.2-2state-all
- Variante 3 estados (all): https://huggingface.co/oteam/grnade-v0.3.2-3state-all
- Variante 3 estados (multi): https://huggingface.co/oteam/grnade-v0.3.2-3state-multi
- Variante 5 estados (all): https://huggingface.co/oteam/grnade-v0.3.2-5state-all
- Variante 5 estados (das): https://huggingface.co/oteam/grnade-v0.3.2-5state-das
- Variante 5 estados (multi): https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
