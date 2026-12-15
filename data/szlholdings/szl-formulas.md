# SZLHOLDINGS/szl-formulas

## Resumen

SZLHOLDINGS/szl-formulas no es un modelo de lenguajes entrenado, sino un repositorio de tipo puntero alojado en Hugging Face bajo la librería `kernels`. Según su propia model card, el repositorio no contiene pesos entrenados ni artefactos cargables: el código real (un kernel) se distribuye desde el repositorio `kernels/SZLHOLDINGS/szl-formulas`, y la fuente de verdad es el repositorio de GitHub `szl-holdings/szl-formulas`.

El repositorio conserva únicamente registros de procedencia, auditoría, BOM y recibos de subidas anteriores, incluido un experimento sustituto ya retirado cuyo `model.joblib` no está presente. La model card advierte explícitamente de que los commits de este repositorio no son revisiones del kernel y de que nunca debe cargarse con `pickle` o `joblib.load` ningún fichero del mismo.

Su relevancia es nula como modelo de IA generativa: se trata de un artefacto de infraestructura (kernel) con licencia Apache-2.0, sin parámetros, sin contexto y sin capacidades de inferencia. Se documenta aquí para dejar constancia de que no debe evaluarse como modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de red neuronal; es un kernel) |
| Parametros totales | no disponible (sin pesos entrenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (la documentación de la página); el artefacto gráfico Orbit v2 se distribuye bajo CC BY 4.0 |
| Formato de pesos | no disponible (sin pesos; el repositorio tiene 0.0 GB) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento asociado. El repositorio se clasifica bajo la librería `kernels` (versión 0.16 o posterior), que carga kernels únicamente desde el repositorio de kernels correspondiente. El contenido versionado aquí son registros históricos de procedencia, auditoría, lista de materiales (BOM) y recibos de publicación, más artefactos gráficos de marca (icono Orbit v2, con hash SHA-256 registrado).

El flujo de publicación descrito en la model card es un workflow `hf-kernel-publish` en GitHub que compila el kernel, lo verifica mediante `get_kernel` y actualiza este puntero. No se documenta ningún dataset, número de tokens, técnica de ajuste (RLHF, DPO) ni innovación de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- No es un modelo generativo: no produce texto, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.
- Su única función técnica es servir de puntero documental al kernel publicado en `kernels/SZLHOLDINGS/szl-formulas`.

## Casos de uso

- Ninguno como modelo de IA. Los escenarios siguientes describen únicamente el uso legítimo del repositorio como artefacto de infraestructura:
- Localización del kernel: un desarrollador que necesite el kernel debe acudir a `kernels/SZLHOLDINGS/szl-formulas` y cargarlo con `get_kernel("SZLHOLDINGS/szl-formulas", version=1, trust_remote_code=True)` tras instalar `kernels>=0.17.2`.
- Auditoría de procedencia: el repositorio conserva registros de auditoría, BOM y recibos que permiten trazar subidas históricas, incluido el experimento sustituto retirado.
- Verificación de integridad de marca: los hashes SHA-256 del icono Orbit v2 permiten comprobar la autenticidad de los artefactos gráficos.
- Referencia de licencias: permite consultar la separación entre Apache-2.0 (documentación) y CC BY 4.0 (arte gráfico).
- Trazabilidad de publicación: el workflow `hf-kernel-publish` documenta cómo se actualiza el puntero tras verificar el kernel.
- Prevención de riesgos: la advertencia explícita contra `pickle`/`joblib.load` sirve como referencia de seguridad para equipos que auditen repositorios de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos ni modelo evaluable.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay pesos ni modelo.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no aplica como modelo. Como kernel, se carga mediante la librería `kernels` (>=0.17.2) con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existe categoría de modelos comparable: se trata de un repositorio de kernel y no de un modelo de lenguajes. Cualquier comparación con modelos de parámetros, contexto o benchmarks carecería de sentido técnico.

## Limitaciones y advertencias

- No contiene pesos entrenados ni build cargable; no puede usarse para inferencia.
- Los commits de este repositorio no son revisiones del kernel; la fuente de verdad es el repositorio de GitHub y el repositorio `kernels/SZLHOLDINGS/szl-formulas`.
- Riesgo de seguridad: la model card prohíbe explícitamente usar `pickle` o `joblib.load` sobre ficheros de este repositorio, ya que la deserialización de pickle puede ejecutar código arbitrario.
- Los registros de procedencia, auditoría, BOM y recibos son históricos y describen subidas anteriores; no cualifican el build actual del kernel.
- El experimento sustituto retirado cuyo `model.joblib` se menciona no está presente en el repositorio.
- Sin idiomas, sin contexto y sin datos de rendimiento: no apto para evaluación como modelo.
- Licencia Apache-2.0 para la documentación; el artefacto gráfico Orbit v2 queda bajo CC BY 4.0, con obligación de atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de adopción verificable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-formulas
- Repositorio de kernel (destino real): https://huggingface.co/kernels/SZLHOLDINGS/szl-formulas
- Fuente de verdad en GitHub: https://github.com/szl-holdings/szl-formulas
- Organización en GitHub: https://github.com/szl-holdings
- Repositorio de marca y arte gráfico: https://github.com/szl-holdings/szl-brand
- Licencia del arte gráfico: https://github.com/szl-holdings/szl-brand/blob/4309f6fce89179331b0b3ed8c99494e76c5be256/kit/LICENSE
- DOI de Zenodo: https://doi.org/10.5281/zenodo.24239653
