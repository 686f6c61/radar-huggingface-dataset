# oteam/alphafold2-multimer-model-2

## Resumen

AlphaFold 2 Multimer es una implementación no oficial del modelo AlphaFold 2 de DeepMind, adaptada para la predicción de estructuras de complejos proteicos multi-cadena. Desarrollado originalmente por John Jumper y colaboradores en DeepMind, esta versión es mantenida por el equipo OFoldX y publicada bajo el identificador `oteam/alphafold2-multimer-model-2`. El modelo resuelve el problema de predecir la estructura tridimensional de complejos proteicos a partir de secuencias de aminoácidos, alineamientos múltiples de secuencias (MSA) y plantillas estructurales opcionales.

La arquitectura se basa en un tronco Evoformer con 48 bloques que actualiza conjuntamente las representaciones de MSA y de pares de residuos, seguido de un módulo estructural de atención por puntos invariantes que predice marcos de cadena principal, ángulos de cadena lateral, coordenadas atómicas y valores de confianza. La variante Multimer extiende el modelo con MSAs emparejados y características relativas entre cadenas para complejos proteicos. Con 93,31 millones de parámetros y 21 pasadas de tronco (frente a 4 en la variante monómero), es relevante para investigadores que necesitan predicción de estructura de complejos sin depender del repositorio oficial de DeepMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + modulo estructural de atencion por puntos invariantes (8 bloques), con 4 bloques extra-MSA |
| Parametros totales | 93.310.091 (93,31 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre MSA de tamano 256 y representaciones de pares de 128) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de prediccion de estructura proteica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de AlphaFold 2: un tronco Evoformer de 48 bloques que actualiza de forma iterativa las representaciones de MSA (tamano 256) y de pares de residuos (tamano 128), con 4 bloques extra-MSA adicionales. Sobre el tronco se sitúa un módulo estructural de 8 bloques basado en atención por puntos invariantes que genera marcos de cadena principal, ángulos de cadena lateral, coordenadas atómicas y valores de confianza (pLDDT, PAE y pTM según la variante). La variante Multimer incorpora MSAs emparejados y características relativas entre cadenas para modelar complejos proteicos, y realiza hasta 21 pasadas de tronco con parada temprana cuando la estructura predicha converge.

El entrenamiento utiliza objetivos estructurales y de MSA enmascarado. La model card no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, por lo que estos datos no están disponibles. La innovación técnica principal respecto a la variante monómero es la extensión a complejos multi-cadena mediante MSAs emparejados y características relativas entre cadenas, junto con la capacidad de parada temprana por convergencia.

## Capacidades

- Predicción de estructura tridimensional de complejos proteicos multi-cadena a partir de secuencias de aminoácidos.
- Predicción de marcos de cadena principal, ángulos de cadena lateral y coordenadas atómicas.
- Estimación de confianza mediante pLDDT, PAE y pTM (según la variante).
- Uso de MSAs emparejados y características relativas entre cadenas para complejos.
- Soporte de plantillas estructurales opcionales (requiere checkpoint con módulo de plantillas).
- Parada temprana cuando la estructura predicha converge (hasta 21 pasadas de tronco).
- Evaluación de complejos objetivo-ligando mediante coordenadas existentes como conjetura inicial (variante initial-guess).
- No soporta generación de texto, código, matemáticas, visión, tool calling ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Predicción de estructura de complejos proteicos: el modelo genera coordenadas atómicas y valores de confianza para complejos multi-cadena a partir de secuencias y MSAs, adecuado para investigadores que estudian interacciones proteína-proteína.
- Diseño de fármacos basado en estructura: la predicción de complejos objetivo-ligando permite modelar sitios de unión y evaluar candidatos antes de la validación experimental.
- Análisis de interacciones en biología estructural: la variante Multimer con MSAs emparejados y características relativas entre cadenas facilita el estudio de interfaces entre subunidades.
- Evaluación de conjeturas iniciales en diseño de binders: la variante initial-guess permite evaluar complejos objetivo-binder usando coordenadas existentes como punto de partida en la primera pasada de reciclado.
- Integración en pipelines de investigación con la librería `ofoldx`: el pipeline `ofoldx.pipeline("fold", model="oteam/alphafold2")` permite ejecutar predicciones de forma programática con control de semilla y número de muestras.
- Ranking de predicciones mediante ensemble CASP14: el pipeline con `oteam/alphafold2-casp14` ordena predicciones por pLDDT medio y permite relajación Amber del mejor modelo con OpenMM y PDBFixer.
- Reproducción de experimentos de AlphaFold-Multimer: al ser una implementación no oficial, permite comparar resultados con el repositorio oficial de DeepMind en entornos que requieran la librería `ofoldx`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 0,4 GB, lo que sugiere que el checkpoint en safetensors ocupa aproximadamente ese espacio, pero no se especifica el consumo de VRAM en ejecución.
- GPU recomendadas: no disponible. La model card menciona la opción `platform="CPU"` en el pipeline de ensemble CASP14, lo que indica soporte de ejecución en CPU.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: la librería `ofoldx` (instalable con `pip install ofoldx`) es la única opción documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / MSA | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/alphafold2-multimer-model-2 | 93,31 M | MSA 256, pares 128 | AGPL-3.0 | Hugging Face (12 descargas) |
| oteam/alphafold2 | 93,315 M | MSA 256, pares 128 | AGPL-3.0 | Hugging Face |
| oteam/alphafold2-ptm | 93,323 M | MSA 256, pares 128 | AGPL-3.0 | Hugging Face |
| AlphaFold 2 oficial (google-deepmind/alphafold) | No disponible en la información | No disponible | No disponible en la información | GitHub |

La comparativa se limita a las variantes del mismo autor disponibles en la información proporcionada. No se dispone de datos de benchmarks ni de parámetros de la implementación oficial de DeepMind en la información disponible.

## Limitaciones y advertencias

- Implementación no oficial: la model card advierte explícitamente de que se trata de una implementación no oficial de AlphaFold 2 y que el equipo de DeepMind no escribió la model card.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso comercial y distribución; es necesario revisar las implicaciones antes de integrar el modelo en productos propietarios.
- Dependencia de la librería `ofoldx`: el modelo requiere esta librería para su uso, lo que limita la portabilidad frente a otras implementaciones.
- Sin datos de benchmarks: no se han publicado resultados de MMLU, HumanEval, GSM8K ni métricas equivalentes en la información disponible, por lo que no se puede evaluar el rendimiento comparativo con rigor.
- Sin información sobre sesgos: no se dispone de datos sobre sesgos conocidos del modelo.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero la predicción de estructuras puede producir modelos con baja confianza (pLDDT bajo) que deben validarse experimentalmente.
- Limitaciones de contexto: no aplica en el sentido de ventana de tokens; el modelo opera sobre MSAs de tamano 256 y representaciones de pares de 128, lo que puede limitar la precisión en complejos muy grandes.
- Restricciones de uso comercial: la licencia AGPL-3.0 puede restringir el uso comercial sin cumplir sus condiciones de copyleft.
- Caveat para producción: el modelo tiene 12 descargas y 0 likes en Hugging Face, lo que sugiere una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-multimer-model-2
- Variante monómero: https://huggingface.co/oteam/alphafold2
- Variante monómero con pTM: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Código: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Librería ofoldx: https://ofoldx.valtech.ai/
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess: https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial: https://github.com/google-deepmind/alphafold
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
