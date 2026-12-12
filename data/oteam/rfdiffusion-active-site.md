# oteam/rfdiffusion-active-site

## Resumen

RFdiffusion (variante active-site) es una implementación no oficial del modelo de difusión para generación de esqueletos proteicos descrito por Watson et al. en Nature (2023), publicada por el equipo OFoldX bajo el identificador `oteam/rfdiffusion-active-site`. El modelo revierte un proceso de difusión sobre marcos de residuos proteicos (frames) utilizando un denoiser con arquitectura tipo RoseTTAFold y actualizaciones estructurales SE(3)-equivariantes, acopladas a una difusión de traslación gaussiana sobre C-alfa y una difusión de rotación IGSO(3).

Esta variante concreta está especializada en el andamiaje (scaffolding) de motivos de sitio activo: dada una especificación de contig y un motivo estructural opcional que representa el sitio activo, el modelo genera esqueletos proteicos que incorporan dicho motivo en una geometría tridimensional plausible. Es relevante para flujos de diseño de proteínas de novo donde se busca injertar funciones enzimáticas o sitios de unión en andamiajes nuevos.

El checkpoint contiene 60.893.745 parámetros (según los pesos en safetensors) y se distribuye en formato safetensors dentro de la librería `ofoldx`, con licencia AGPL-3.0. No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino que opera sobre representaciones estructurales de proteínas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Denoiser tipo RoseTTAFold con actualizaciones SE(3)-equivariantes; difusión sobre marcos de residuos (traslación gaussiana C-alfa + rotación IGSO(3)) |
| Parámetros totales | 60.893.745 (≈60,9 M; la model card indica 59,892 M con el vocabulario de tokens de OFoldX) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre especificaciones de contig y motivos estructurales, no sobre contexto textual) |
| Tipos de cuantización | No disponible (no se documentan cuantizaciones para este checkpoint) |
| Idiomas soportados | No disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa una difusión inversa sobre frames de residuos proteicos. El denoiser sigue un diseño tipo RoseTTAFold con 32 bloques principales, 4 bloques extra y 4 bloques de refinamiento, con tamaños de MSA de 256 y de pares de 128, y 50 pasos de difusión. El muestreador combina difusión gaussiana sobre traslaciones de C-alfa con difusión de rotaciones en IGSO(3), y las actualizaciones estructurales son SE(3)-equivariantes. Las características de secuencia, MSA, pares, plantilla y timestep proporcionan el condicionamiento específico del modelo, y se emplea self-conditioning a lo largo de los pasos de difusión.

El entrenamiento parte de un ajuste fino sobre RoseTTAFold usando estructuras proteicas del PDB, incluyendo monómeros y complejos proteicos, y el objetivo es recuperar esqueletos proteicos a partir de coordenadas ruidosas con condicionamiento estructural opcional. La model card no detalla el número exacto de tokens de entrenamiento ni la composición precisa del dataset, ni menciona etapas de RLHF o DPO (no aplicables a este tipo de modelo). Esta variante concreta (active-site) corresponde al checkpoint `ActiveSite_ckpt.pt` del repositorio original y está orientada al andamiaje de motivos de sitio activo.

## Capacidades

- Generación de esqueletos proteicos de novo a partir de especificaciones de contig.
- Andamiaje (scaffolding) de motivos estructurales, con especialización en motivos de sitio activo.
- Condicionamiento por secuencia, MSA, pares, plantilla y timestep.
- Generación de estructuras con identidad de residuo desconocida (`UNK`), pensadas para ser secuenciadas después con un modelo de diseño de secuencia como ProteinMPNN.
- Modelado de monómeros y complejos proteicos (según el entrenamiento sobre PDB).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso textual ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Andamiaje de sitios activos enzimáticos: dado un motivo que define la geometría de un sitio activo, el modelo genera esqueletos que lo incorporan, adecuado para rediseñar enzimas sobre andamiajes nuevos.
- Diseño de proteínas de novo con restricciones geométricas: se especifican segmentos generados y motivos fijos mediante `RfDiffusionPlacements`, y el modelo produce esqueletos compatibles con esas restricciones.
- Generación de candidatos para pipelines de diseño de proteínas: los esqueletos generados se pasan a ProteinMPNN para asignar secuencias y después a predictores de estructura para validación.
- Investigación en ingeniería de proteínas: exploración de topologías alternativas que albergan un motivo funcional concreto antes de síntesis experimental.
- Diseño de andamiajes para catálisis: útil en proyectos que buscan reproducir geometrías de sitio activo conocidas en contextos estructurales distintos.
- Docencia y prototipado metodológico: al ser una implementación abierta en `ofoldx`, sirve para estudiar y reproducir flujos de difusión aplicados a estructura proteica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~60,9 M de parámetros el peso en precisión completa ronda los 0,24 GB, por lo que la VRAM vendrá dominada por las activaciones del denoiser y las features de MSA/pares, no por los pesos.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cualquier GPU con suficiente memoria para las activaciones del pipeline de difusión debería ser viable.
- Cabe en GPU de consumo: probable por el reducido número de parámetros, aunque no se documenta una cifra de VRAM mínima.
- Opciones de despliegue: librería `ofoldx` (pip install ofoldx) con pipeline `design`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/rfdiffusion-active-site | ≈60,9 M | No aplica | Andamiaje de sitio activo (difusión estructural) | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/rfdiffusion-base | ≈59,9 M | No aplica | Generación de novo y andamiaje de motivos | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/rfdiffusion-complex-base | ≈59,9 M | No aplica | Diseño de complejos y binders | AGPL-3.0 | Hugging Face (OFoldX) |
| RFdiffusion oficial (RosettaCommons) | No disponible | No aplica | Difusión estructural (referencia) | No disponible en la información | GitHub (RosettaCommons) |

## Limitaciones y advertencias

- Implementación no oficial: la model card advierte explícitamente de que no fue escrita por el equipo original de RFdiffusion y de que la implementación es de OFoldX.
- Los residuos generados tienen identidad desconocida (`UNK`); es obligatorio usar un modelo de diseño de secuencia (p. ej. ProteinMPNN) para asignar aminoácidos.
- No es un modelo de lenguaje: no procesa texto, no mantiene diálogo y no soporta tool calling ni agentes.
- Riesgo de alucinación estructural: como todo generador de estructuras, puede producir esqueletos geométricamente plausibles pero no validados experimentalmente; requiere filtrado y validación con predictores de estructura.
- Sesgos de datos: entrenado sobre estructuras del PDB, por lo que hereda los sesgos de cobertura y composición de dicha base de datos.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y puede condicionar el uso comercial; conviene revisar los términos antes de integrarlo en productos.
- No se documentan cuantizaciones ni cifras de latencia, lo que dificulta planificar despliegues en producción.
- El uso previsto es investigación en diseño de proteínas; no se documentan garantías para aplicaciones clínicas o biotecnológicas reguladas.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/rfdiffusion-active-site
- Variante base: https://huggingface.co/oteam/rfdiffusion-base
- Variante base epoch8: https://huggingface.co/oteam/rfdiffusion-base-epoch8
- Variante complex-base: https://huggingface.co/oteam/rfdiffusion-complex-base
- Variante complex-beta: https://huggingface.co/oteam/rfdiffusion-complex-beta
- Variante complex-fold-base: https://huggingface.co/oteam/rfdiffusion-complex-fold-base
- Variante inpaint-seq: https://huggingface.co/oteam/rfdiffusion-inpaint-seq
- Variante inpaint-seq-fold: https://huggingface.co/oteam/rfdiffusion-inpaint-seq-fold
- Código OFoldX (rfdiffusion): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Librería ofoldx: https://ofoldx.valtech.ai/
- Paper RFdiffusion: https://doi.org/10.1038/s41586-023-06415-8
- Repositorio oficial RFdiffusion: https://github.com/RosettaCommons/RFdiffusion
- PDB: https://www.rcsb.org/
