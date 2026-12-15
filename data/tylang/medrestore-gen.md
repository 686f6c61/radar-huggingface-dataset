# TYLANG/MedRestore-Gen

## Resumen

MedRestore-Gen es un proyecto de investigación de TYLANG que explora la restauración de cortes de TC de tórax simulados como baja dosis mediante difusión residual condicional. El modelo predice el residuo `r = x - y` respecto a la imagen de referencia de dosis completa, de modo que la salida restaurada `x_hat = y + r_hat` queda anclada a la entrada observada y se desincentiva la invención de anatomía. La arquitectura es una U-Net condicional con condicionamiento en el timestep de difusión y, en variantes dose-aware, en la fracción de dosis simulada.

El proyecto compara varias ramas: difusión condicional sobre imagen completa (A), difusión residual pura (B), difusión residual con restricción de preservación de contornos (C, con barrido de λ), un filtro clásico de medias no locales (NLM) y una U-Net de regresión directa con pérdida L1 (P2). Los resultados son exploratorios, sobre una cohorte congelada de 5 pacientes de test y 5 de validación, y no se formula ninguna afirmación diagnóstica: todo el trabajo es de carácter investigador.

El repositorio de Hugging Face está prácticamente vacío (tamaño 0,0 GB, 0 descargas, 0 likes, sin licencia ni idiomas declarados) y el proyecto se encuentra en fase 4.16, con el empaquetado de envío en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net condicional para difusión (DDPM/DDIM) con predicción de ruido en dominio residual; condicionamiento por timestep y, en variantes dose-aware, por fracción de dosis |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin texto) |
| Licencia | no disponible |
| Formato de pesos | no disponible (se mencionan checkpoints en `checkpoints/phase4/`, 22 registrados, sin formato especificado) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net condicional entrenada con pérdida de predicción de ruido (epsilon) en el dominio del residuo. El muestreo se realiza con DDIM a 50 pasos y eta=0 (determinista). La rama A predice la imagen completa en el dominio de la imagen y mostró un fallo grave de colapso de la clase aire (Dice de aire en torno a 0,000007–0,001589). La rama B aplica difusión residual con MSE puro sobre el residuo. La rama C añade una restricción de preservación de contornos con peso λ (valores evaluados: 0,00, 0,05, 0,10 y 0,20). La línea base P2 es una U-Net de regresión directa con pérdida L1, de una sola pasada y de la misma familia arquitectónica.

Los datos provienen de TCIA LDCT-and-Projection-Data, subconjunto de tórax Siemens: 49 pacientes y 17 010 pares de cortes emparejados verificados. La degradación de baja dosis se simula en el dominio de proyección (transformada de Radon más retroproyección filtrada, con ruido de Poisson en proyección) a niveles de dosis del 10 % y del 25 %. La partición es por paciente (semilla 42): 39 de entrenamiento, 5 de validación y 5 de test. El preprocesado fija un recorte de unidades Hounsfield en [-1000, 1500] HU normalizado linealmente a [-1, 1], con máscara corporal basada en HU > -900. Los objetivos de segmentación son pseudoetiquetas derivadas de HU (aire <= -900, baja atenuación entre -900 y -200, tejido blando entre -200 y +200, hueso > +200), no anotaciones humanas. El protocolo de evaluación está congelado (v1.4.2, `LOCKED_PRE_TEST`, SHA-256 `1ccdaaeab2d84c945bffef768b7d2fa1bfe452133a21aa94d7cde8a53010d1a0`).

## Capacidades

- Restauración de cortes de TC de tórax degradados de forma simulada (baja dosis al 10 % y 25 %) mediante predicción de residuo.
- Condicionamiento por timestep de difusión y, en variantes dose-aware, por fracción de dosis simulada.
- Restricción opcional de preservación de contornos controlada por el hiperparámetro λ.
- Evaluación de fidelidad de intensidad (PSNR, MAE, RMSE, SSIM) y de error de contorno.
- Evaluación de utilidad aguas abajo mediante segmentación con pseudoetiquetas derivadas de HU.
- Estimación de variabilidad del muestreador con K=5 (no es incertidumbre predictiva calibrada).
- No dispone de capacidades de texto, código, visión general, tool calling ni agentes.

## Casos de uso

- Investigación en restauración de imagen médica: el modelo sirve como banco de pruebas para comparar difusión residual frente a regresión directa en un protocolo congelado y reproducible.
- Estudio de preservación de contornos: la rama C con λ ajustable permite analizar el compromiso entre fidelidad de intensidad y error de contorno en cortes de tórax.
- Análisis de degradación simulada en dominio de proyección: útil para estudiar cómo afecta el ruido de Poisson a dosis del 10 % y 25 % antes de plantear adquisiciones reales.
- Evaluación de utilidad aguas abajo: permite medir si la restauración mejora una segmentación posterior basada en umbrales de HU, aunque los resultados reportados no muestran mejora con aumento sintético.
- Docencia y reproducción metodológica: el repositorio incluye configuración congelada, manifiestos de partición por paciente y scripts de auditoría, adecuados para replicar el pipeline completo.
- Línea base para futuros modelos clínicos: P2 (regresión L1) y las ramas C pueden servir de referencia frente a modelos más complejos en cohortes ampliadas.

## Benchmarks y rendimiento

Resultados exploratorios sobre la cohorte congelada de 5 pacientes de test (no confirmatorios):

| Metrica | P2 (regresion L1) | C lambda=0.10 | C lambda=0.05 | A |
|---|---|---|---|---|
| PSNR_body (dB) | 30,715 | no disponible | no disponible | no disponible |
| MAE_body (HU) | 57,018 | no disponible | no disponible | no disponible |
| RMSE_body (HU) | 73,591 | no disponible | no disponible | no disponible |
| MAE_outside (HU) | 25,204 | no disponible | no disponible | no disponible |
| SSIM_bgfilled | 0,822731 | no disponible | no disponible | no disponible |
| MAE de contorno | 0,156390 | 0,145464 | 0,146886 | no disponible |
| Dice de aire | no disponible | no disponible | no disponible | ~0,000007–0,001589 |

Hallazgos principales: P2 lidera todas las métricas de fidelidad de intensidad; C con λ=0,10 lidera el MAE de contorno, seguida de C con λ=0,05; no existe un ganador universal y P2 y C son complementarios. La aumentación con restauración sintética no demostró mejora en la segmentación aguas abajo frente a entrenamiento solo con datos reales. Las desviaciones estándar con K=5 miden variabilidad del muestreador, no incertidumbre predictiva calibrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamaño del modelo ni el número de parámetros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el proyecto se describe como pipeline de investigación con scripts en `scripts/phase4/`, no como servicio de inferencia.
- Latencia y throughput estimados: no disponible; solo se indica muestreo DDIM con 50 pasos y eta=0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MedRestore-Gen (P2 / C) | Restauracion CT con difusion residual y regresion | no disponible | no aplica | Exploratorio en 5 pacientes; PSNR_body 30,715 dB (P2) | no disponible | Repo HF vacio (0,0 GB) |
| NLM (linea base P1) | Filtro clasico de medias no locales | no aplica | no aplica | Incluido como linea base en el estudio | no disponible | Implementacion en el proyecto |
| Difusion condicional sobre imagen (A) | DDPM condicional | no disponible | no aplica | Colapso de clase aire (Dice ~0,000007–0,001589) | no disponible | Rama interna del proyecto |

No se dispone de comparación con modelos externos de restauración de TC en la información proporcionada.

## Limitaciones y advertencias

- Los resultados son exploratorios y se basan en una cohorte de 5 pacientes de test; no admiten conclusiones confirmatorias.
- La degradación de baja dosis es simulada en dominio de proyección y no equivale a TC de baja dosis adquirida clínicamente; los hallazgos pueden no transferirse a otros fabricantes, kernels o regiones anatómicas.
- Los objetivos de segmentación son pseudoetiquetas derivadas de HU, no anotaciones humanas; el Dice aguas abajo mide movimiento de fronteras de umbral, no precisión anatómica clínica.
- No se formula ninguna afirmación diagnóstica; el uso previsto es exclusivamente de investigación.
- La rama A presenta colapso severo de la clase aire.
- La aumentación con restauración sintética no mostró mejora en la segmentación aguas abajo.
- La incertidumbre con K=5 refleja variabilidad del muestreador, no incertidumbre predictiva calibrada.
- Licencia no declarada en el repositorio; no se puede asumir uso comercial.
- El repositorio de Hugging Face no contiene pesos ni documentación publicada (tamaño 0,0 GB, sin descargas).
- Los datos DICOM originales no se redistribuyen y su acceso requiere el acuerdo de uso de TCIA.

## Enlaces

- Hugging Face: https://huggingface.co/TYLANG/MedRestore-Gen
- Dataset de origen (TCIA LDCT-and-Projection-Data): no disponible como enlace directo en la información proporcionada
- Alternativa de acceso libre (LIDC-IDRI con degradación simulada): no disponible como enlace directo en la información proporcionada
- Paper, blog, repositorio de código o demo: no disponible
